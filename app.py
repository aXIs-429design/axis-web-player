import datetime
import time

import streamlit as st

from components.player_component import render_player
from data.database import get_singing_playlist


def log_status(message, level="INFO"):
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] [{level}] {message}")


log_status("=== App Sequence Started ===")
boot_start = time.time()


@st.cache_data(ttl=3600)
def get_playlist_cached():
    log_status("Cache missed or expired. Loading playlist from CSV...", "DEBUG")
    data = get_singing_playlist()
    log_status(f"Playlist load complete. Found {len(data)} items.", "SUCCESS")
    return data


st.set_page_config(
    page_title="aXIs Web Player",
    page_icon="🦋",
    layout="wide",
)

st.markdown(
    """
    <style>
    .block-container { padding-top: 0.5rem !important; padding-bottom: 0.5rem !important; padding-left: 0rem !important; padding-right: 0rem !important; max-width: none !important; }
    header, footer { visibility: hidden; height: 0; }
    .stApp { background-color: #0e1117; }
    [data-testid="stVerticalBlock"] > div:first-child { margin-top: -20px !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

try:
    all_playlist = get_playlist_cached()
    if not all_playlist:
        log_status("Playlist is empty after loading!", "WARNING")
    else:
        sample = all_playlist[0]
        log_status(f"Payload ready: {len(all_playlist)} tracks.")
        log_status(
            f"Sample Check: Stream='{sample.get('stream_title')}', Date='{sample.get('date_short')}', VideoID='{sample.get('video_id')}'",
            "DEBUG",
        )
except Exception as e:
    log_status(f"Critical error during boot: {str(e)}", "ERROR")
    all_playlist = []

log_status("Injecting data into Player Component...")
render_player(all_playlist)

boot_end = time.time()
log_status(f"=== App Ready (Total Time: {boot_end - boot_start:.2f}s) ===")