import csv
import glob
import os
import re
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pandas as pd


def _get_project_root() -> Path:
    # data/database.py の親ディレクトリをプロジェクトルートとみなす
    return Path(__file__).resolve().parent.parent


def _get_export_dir() -> Path:
    export_dir = _get_project_root() / "data" / "sheet_exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    return export_dir


def _extract_video_and_start(url_str: str) -> tuple[str, int]:
    if not url_str:
        return "", 0
    s = str(url_str).strip()
    if not s.startswith("http"):
        return "", 0

    parsed = urlparse(s)
    video_id = ""

    if "youtu.be" in parsed.netloc:
        vid = parsed.path.lstrip("/").split("/")[0]
        if re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
            video_id = vid
    else:
        qs = parse_qs(parsed.query)
        if "v" in qs and qs["v"]:
            vid = qs["v"][0]
            if re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
                video_id = vid
        if not video_id:
            m = re.search(r"/(?:embed|shorts|live)/([A-Za-z0-9_-]{11})", parsed.path)
            if m:
                video_id = m.group(1)

    if not video_id:
        return "", 0

    start_sec = 0
    qs = parse_qs(parsed.query)
    raw_t = ""
    if "t" in qs and qs["t"]:
        raw_t = qs["t"][0]
    elif "start" in qs and qs["start"]:
        raw_t = qs["start"][0]
    elif parsed.fragment:
        m_frag = re.search(r"(?:^|&)t=([0-9hms]+)", parsed.fragment)
        if m_frag:
            raw_t = m_frag.group(1)

    if raw_t:
        if re.fullmatch(r"\d+", raw_t):
            start_sec = int(raw_t)
        else:
            h = int(m_h.group(1)) if (m_h := re.search(r"(\d+)h", raw_t)) else 0
            m = int(m_m.group(1)) if (m_m := re.search(r"(\d+)m", raw_t)) else 0
            sec = int(m_s.group(1)) if (m_s := re.search(r"(\d+)s", raw_t)) else 0
            start_sec = h * 3600 + m * 60 + sec

    return video_id, start_sec


def _format_date_short(raw_date: str) -> str:
    if not raw_date:
        return "Unknown"
    s = str(raw_date).strip()
    m = re.search(r"(20\d{2})[-/年.]?(\d{1,2})[-/月.]?(\d{1,2})", s)
    if m:
        return f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    return s[:10] if len(s) >= 10 else s


def load_live_archives_map(archive_csv_path: str | Path | None = None) -> dict[str, dict]:
    """
    xiden_live_list.csv（またはアーカイブ一覧CSV）から video_id -> 配信メタデータの辞書を作成する。
    """
    if archive_csv_path is None:
        candidate = _get_export_dir() / "xiden_live_list.csv"
    else:
        candidate = Path(archive_csv_path)

    meta_map: dict[str, dict] = {}
    if not candidate.exists():
        print(f"[WARN] ライブ配信一覧CSVが見つかりません: {candidate}")
        return meta_map

    try:
        df = pd.read_csv(candidate, dtype=str).fillna("")
    except Exception as e:
        print(f"[WARN] ライブ配信一覧CSVの読み込みに失敗しました: {e}")
        return meta_map

    for _, row in df.iterrows():
        title = str(
            row.get("タイトル", "") or row.get("title", "") or row.get("stream_title", "")
        ).strip()
        raw_url = str(row.get("URL", "") or row.get("url", "")).strip()
        vid = str(row.get("video_id", "")).strip()
        if not vid and raw_url:
            vid, _ = _extract_video_and_start(raw_url)
        if not vid:
            continue

        published_at = str(
            row.get("published_at", "") or row.get("配信日", "") or row.get("日付", "")
        ).strip()
        date_short = _format_date_short(published_at or title)

        meta_map[vid] = {
            "stream_title": title or f"配信 ({vid})",
            "published_at": published_at,
            "date_short": date_short,
        }

    print(f"[INFO] 配信メタデータ読込件数: {len(meta_map)} ({candidate.name})")
    return meta_map


def _find_url_extract_csv() -> Path | None:
    export_dir = _get_export_dir()
    project_root = _get_project_root()
    search_dirs = [
        export_dir,
        Path.cwd() / "data" / "sheet_exports",
        project_root / "data",
        Path.cwd(),
    ]

    found: list[Path] = []
    for d in search_dirs:
        if d.is_dir():
            for p_str in glob.glob(str(d / "*.csv")):
                p = Path(p_str).resolve()
                name_low = p.name.lower()
                if (
                    "song_durations" in name_low
                    or "live_list" in name_low
                    or "archives" in name_low
                ):
                    continue
                if p not in found:
                    found.append(p)

    if not found:
        return None

    url_files = [p for p in found if "DB_URL" in p.name.lower()]
    pool = url_files if url_files else found
    pool.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return pool[0]


def _find_header_row_index(raw: pd.DataFrame) -> int | None:
    for idx in range(min(30, len(raw))):
        cells = [str(c).strip() for c in raw.iloc[idx].tolist()]
        if any("曲名" in c for c in cells) and any("URL" in c.upper() for c in cells):
            return idx
    return None


def load_song_durations(csv_path: Path) -> dict[str, int]:
    durations: dict[str, int] = {}
    if csv_path.exists():
        with open(csv_path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f, skipinitialspace=True, quotechar='"')
            for row in reader:
                try:
                    title = row["title"].strip()
                    artist = row["artist"].strip()
                    sec = int(row["duration_sec"])
                    durations[f"{title}_{artist}"] = sec
                    durations.setdefault(title, sec)
                except (ValueError, KeyError, AttributeError):
                    continue
    return durations


def sort_playlist_items(playlist: list[dict], order: str = "newest") -> list[dict]:
    reverse = order != "oldest"

    def _has_valid_date(item: dict) -> bool:
        pub = str(item.get("published_at") or "").strip()
        ds = str(item.get("date_short") or "").strip()
        return bool(pub) or (bool(ds) and ds != "Unknown")

    with_date = [x for x in playlist if _has_valid_date(x)]
    without_date = [x for x in playlist if not _has_valid_date(x)]

    with_date.sort(
        key=lambda x: (
            str(x.get("published_at") or x.get("date_short") or ""),
            str(x.get("stream_title") or ""),
            int(x.get("start") or 0),
        ),
        reverse=reverse,
    )
    return with_date + without_date


def get_singing_playlist() -> list[dict]:
    project_root = _get_project_root()
    durations_path = project_root / "data" / "song_durations.csv"
    if not durations_path.exists():
        durations_path = Path(__file__).resolve().parent / "song_durations.csv"

    csv_path = _find_url_extract_csv()
    if not csv_path:
        print("[WARN] URL抽出CSVが見つかりません。")
        return []

    print(f"[INFO] 読み込みCSV: {csv_path}")
    stream_meta_map = load_live_archives_map()
    song_durations = load_song_durations(durations_path)

    raw = pd.read_csv(csv_path, header=None, dtype=str).fillna("")
    header_idx = _find_header_row_index(raw)
    if header_idx is None:
        print("[WARN] ヘッダー行（曲名 / URL）が見つかりませんでした。")
        return []

    header_cells = [str(c).strip() for c in raw.iloc[header_idx].tolist()]
    title_col = next((i for i, c in enumerate(header_cells) if "曲名" in c), 2)
    artist_col = next((i for i, c in enumerate(header_cells) if "アーティスト" in c), 3)
    url_start_col = next((i for i, c in enumerate(header_cells) if "URL" in c.upper()), 7)

    playlist: list[dict] = []
    for r_idx in range(header_idx + 1, len(raw)):
        row = raw.iloc[r_idx].tolist()
        title = str(row[title_col]).strip() if title_col < len(row) else ""
        artist = str(row[artist_col]).strip() if artist_col < len(row) else ""
        if not title or title.startswith("※"):
            continue

        duration = song_durations.get(f"{title}_{artist}", song_durations.get(title, 240))

        for c_idx in range(url_start_col, len(row)):
            cell_val = str(row[c_idx]).strip()
            if not cell_val:
                continue
            video_id, start_sec = _extract_video_and_start(cell_val)
            if not video_id:
                continue

            meta = stream_meta_map.get(video_id, {})
            stream_title = meta.get("stream_title") or f"配信 ({video_id})"
            published_at = meta.get("published_at") or ""
            date_short = meta.get("date_short") or "Unknown"

            playlist.append(
                {
                    "title": title,
                    "artist": artist or "XIDEN",
                    "stream_title": stream_title,
                    "published_at": published_at,
                    "video_id": video_id,
                    "start": start_sec,
                    "end": start_sec + duration + 10,
                    "date_short": date_short,
                }
            )

    playlist = sort_playlist_items(playlist, order="newest")
    print(f"[INFO] 抽出完了件数: {len(playlist)}")
    return playlist