# 🦋 aXIs Web Player ⛓

XIDENさんの歌唱配信（歌枠）を、より深く、シームレスに楽しむための非公式Webプレイヤー。
スプレッドシート由来のCSVデータとYouTubeアーカイブ一覧に基づいた楽曲管理と、ストレスのない自動遷移機能を提供します。

## ◢ Overview
このプロジェクトは、YouTubeの歌唱ログやタイムスタンプ情報をアーカイブし、独自のインターフェースで再生することを目的に開発されました。
UIはXIDENさんをイメージし、ネオンパープルのアクセントを基調としたダークテーマで構築されています。

## ◢ Features
- **Seamless Transition & Seek**: 楽曲の終了時刻に合わせた自動スキップ、シャッフル再生、プログレスバーのクリックシークに対応。
- **CSV & Archive Integration**: `URL抽出` CSV（横並びURL・タイムスタンプ）と `xiden_live_list.csv`（配信タイトル・公開日）、`data/song_durations.csv`（楽曲尺）を組み合わせたデータ構築（SQLite `utawaku.db` 依存から移行済み）。
- **Flexible Filtering & Sort**: 曲名・アーティスト名による絞り込み（表記ゆれ正規化対応）、ライブ一覧に紐づく配信ごとのフィルタリング、最新順・古い順の並び替えに対応。
- **Gothic-Mode UI**: 没入感を高めるフルワイド・ダークモードインターフェース（プレイヤー／プレイリストの表示切り替え対応）。

## 🛠 Tech Stack
- **Language**: Python / JavaScript / HTML / CSS
- **Framework**: Streamlit (`streamlit.components.v1.html`)
- **Data Processing**: pandas, CSV exports
- **Player API**: YouTube IFrame Player API
- **Styling**: Custom CSS (Gothic-Modern Dark Style)

## ◢ Directory Structure（想定構成）
```text
.
├── app.py
├── player_component.py
├── requirements.txt
└── data/
    ├── database.py
    ├── song_durations.csv
    └── sheet_exports/
        ├── URL抽出.csv          # スプレッドシートからエクスポートしたCSV
        └── xiden_live_list.csv    # YouTube配信一覧（video_id / タイトル / published_at 等）
```

## ◢ Setup & Installation

```bash
# リポジトリのクローン
git clone https://github.com/あなたのユーザー名/axis-web-player.git
cd axis-web-player

# ライブラリのインストール
pip install -r requirements.txt

# 必要なCSVファイルを配置
# - data/sheet_exports/ に URL抽出.csv と xiden_live_list.csv を配置
# - data/song_durations.csv を配置

# アプリの起動
streamlit run app.py
```

## ◢ Notes
- 本ツールは非公式のファンメイドWebプレイヤーです。
- 配信メタデータや楽曲尺CSVの更新状況によって、一部トラックの自動遷移タイミングや表示情報が変動する場合があります。