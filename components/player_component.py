import json
import streamlit as st
import streamlit.components.v1 as components


def render_player(playlist):
    playlist_json = json.dumps(playlist or [], ensure_ascii=False)

    html_code = f"""
    <div style="width: 100%; height: 900px; background: #050505; padding: 0 0 40px 0; display: flex; justify-content: center; box-sizing: border-box;">
        <div id="main-layout" style="display: flex; height: 850px; width: calc(100% - 10px); background: #050505; font-family: 'Inter', sans-serif; color: #D1C4E9; overflow: hidden; border: 1px solid #4A148C; border-radius: 12px; box-sizing: border-box; box-shadow: 0 0 25px rgba(123, 31, 162, 0.3);">
            
            <div id="player-side" style="flex: 0 0 65%; padding: 25px; display: flex; flex-direction: column; justify-content: center; border-right: 1px solid #1A0A23; box-sizing: border-box; transition: flex 0.3s ease;">
                <div id="player" style="width: 100%; aspect-ratio: 16/9; background: #000; border-radius: 8px; overflow: hidden; border: 1px solid #1A0A23;"></div>
                
                <div id="now-playing" style="margin-top: 20px;">
                    <div id="timer-display" style="font-family: 'Courier New', monospace; font-size: 0.7rem; color: #9575CD; margin-bottom: 12px; display: flex; align-items: center; gap: 8px;">
                        <span id="timer-label" style="letter-spacing: 1px;">INITIALIZING...</span>
                        <div onclick="seekVideo(event)" style="flex:1; height:6px; background:#1A0A23; border-radius:3px; cursor:pointer; position:relative;">
                            <div id="timer-bar" style="width:0%; height:100%; background:#B287FD; box-shadow: 0 0 8px #7B1FA2; transition: width 0.5s linear; border-radius:3px;"></div>
                        </div>
                    </div>

                    <div style="display: flex; justify-content: space-between; align-items: flex-end;">
                        <div style="flex: 1;">
                            <p id="stream-name" 
                                onclick="openSourceVideo()" 
                                style="font-size: 0.75rem; color: #7B1FA2; margin: 0; font-weight: 700; letter-spacing: 2px; font-family: 'Courier New', monospace; cursor: pointer; display: inline-block; user-select: none;" 
                                title="YouTubeで配信画面を開く">
                            </p>
                            <h2 id="song-title" style="margin: 5px 0; font-size: 1.8rem; font-weight: 800; color: #FFFFFF; text-shadow: 0 0 10px rgba(178, 135, 253, 0.3);">Selecting...</h2>
                            
                            <div style="display: flex; align-items: center; gap: 15px; margin-top: 5px;">
                                <p id="artist-name" style="margin: 0; color: #B287FD; font-size: 1.1rem; font-weight: 500;"></p>
                                <span id="stream-date" style="font-size: 0.75rem; color: #9575CD; font-family: 'Courier New', monospace; border: 1px solid #4A148C; padding: 2px 6px; border-radius: 4px;"></span>
                            </div>
                        </div>
                        <button id="show-list-btn" class="ctrl-btn" onclick="togglePlaylist()" style="display: none; padding: 6px 12px;">SHOW LIST</button>
                    </div>
                </div>
            </div>

            <div id="playlist-side" style="flex: 1; display: flex; flex-direction: column; background: #0D0512; height: 100%; overflow: hidden; box-sizing: border-box; transition: flex 0.3s ease;">
                <div id="filter-area" style="padding: 15px 20px; border-bottom: 1px solid #1A0A23; background: #0D0512; box-sizing: border-box;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
                        <h3 style="color: #9575CD; font-size: 0.6rem; font-weight: 800; margin: 0; letter-spacing: 2px; font-family: 'Courier New', monospace;">SYSTEM.CONTROLS</h3>
                        <div style="display: flex; gap: 4px;">
                            <button class="ctrl-btn" onclick="togglePlayer()" id="tgl-player-btn">HIDE PLAYER</button>
                            <button class="ctrl-btn" onclick="togglePlaylist()">HIDE LIST</button>
                        </div>
                    </div>
                    
                    <div style="display: flex; gap: 8px; margin-bottom: 12px; height: 38px;">
                        <div style="position: relative; flex-grow: 1;">
                            <input type="text" id="search-input" value="" placeholder="曲名・アーティストを検索..." 
                                   style="width: 100%; height: 100%; box-sizing: border-box; padding: 10px 35px 10px 10px; background: #1A0A23; border: 1px solid #7B1FA2; color: #D1C4E9; border-radius: 6px; outline: none; font-size: 0.8rem;">
                            <span id="clear-search" onclick="clearSearch()" 
                                  style="position: absolute; right: 10px; top: 50%; transform: translateY(-50%); color: #7B1FA2; cursor: pointer; font-size: 1.2rem; display: none;">
                                &times;
                            </span>
                        </div>

                        <div id="shuffle-toggle" onclick="toggleShuffle()" title="ランダム再生">
                            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <polyline points="16 3 21 3 21 8"></polyline>
                                <line x1="4" y1="20" x2="21" y2="3"></line>
                                <polyline points="21 16 21 21 16 21"></polyline>
                                <line x1="15" y1="15" x2="21" y2="21"></line>
                                <line x1="4" y1="4" x2="9" y2="9"></line>
                            </svg>
                        </div>
                    </div>
                    
                    <div class="custom-select-wrapper" id="stream-select-wrapper">
                        <div class="custom-select-trigger" onclick="toggleSelect()">
                            <span id="selected-stream-text">すべての配信から表示</span>
                            <div class="arrow"></div>
                        </div>
                        <div class="custom-options" id="stream-options-container">
                            <div class="custom-option selected" data-value="All" onclick="selectOption('All', 'すべての配信から表示')">すべての配信から表示</div>
                        </div>
                    </div>

                    <div class="filter-section" style="margin-top: 15px;">
                        <div style="color: #9575CD; font-size: 0.6rem; font-weight: 800; margin-bottom: 5px; margin-left: 5px; letter-spacing: 1px; font-family: 'Courier New', monospace;">SYSTEM.SORT_ORDER</div>
                        <div class="custom-select-wrapper" id="sort-select-wrapper">
                            <div class="custom-select-trigger" onclick="toggleSortSelect()">
                                <span id="selected-sort-text">最新順</span>
                                <div class="arrow"></div>
                            </div>
                            <div class="custom-options" id="sort-options-container">
                                <div class="custom-option selected" data-value="newest" onclick="selectSortOption('newest', '最新順')">最新順</div>
                                <div class="custom-option" data-value="oldest" onclick="selectSortOption('oldest', '古い順')">古い順</div>
                            </div>
                        </div>
                    </div>
                </div>
                <div id="playlist-items" style="flex: 1; overflow-y: auto; padding: 10px; box-sizing: border-box; background: #050505;"></div>
            </div>
        </div>
    </div>

    <script>
        var allTracks = Array.isArray({playlist_json}) ? {playlist_json} : [];
        var filteredTracks = allTracks;
        var currentIndex = 0;
        var currentKey = null;
        var player;
        var isYtReady = false;
        var filtersInitialized = false;
        var isPlayerVisible = true;
        var isPlaylistVisible = true;
        var currentFilterVal = "All";
        var trackStartTime = 0;
        var debounceTimer = null;
        var isShuffle = false;

        function compactText(str) {{
            return normalizeText(str).replace(/\s+/g, "");
        }}

        function sortArrayInPlace(arr, type) {{
            var isNewest = (type !== 'oldest');
            arr.sort((a, b) => {{
                var da = (a.published_at || (a.date_short && a.date_short !== "Unknown" ? a.date_short : ""));
                var db = (b.published_at || (b.date_short && b.date_short !== "Unknown" ? b.date_short : ""));

                if (!da && !db) return 0;
                if (!da) return 1;
                if (!db) return -1;

                var cmp = isNewest ? db.localeCompare(da) : da.localeCompare(db);
                if (cmp !== 0) return cmp;

                var sa = a.stream_title || "";
                var sb = b.stream_title || "";
                var streamCmp = isNewest ? sb.localeCompare(sa) : sa.localeCompare(sb);
                if (streamCmp !== 0) return streamCmp;

                return (Number(a.start) || 0) - (Number(b.start) || 0);
            }});
        }}

        function updateEmptyState() {{
            document.getElementById('song-title').innerText = allTracks.length === 0 ? "No Data" : "No Matching Tracks";
            document.getElementById('artist-name').innerText = allTracks.length === 0 ? "CSVデータが空です" : "検索条件を変更してください";
            document.getElementById('stream-name').innerText = "";
            document.getElementById('stream-date').innerText = "";
            document.getElementById('timer-label').innerText = "IDLE";
            document.getElementById('timer-bar').style.width = "0%";
        }}

        window.seekVideo = function(event) {{
            if (!player || typeof player.getDuration !== 'function') return;

            const bar = event.currentTarget;
            const rect = bar.getBoundingClientRect();
            const offsetX = event.clientX - rect.left;
            const width = rect.width;
            const percentage = Math.max(0, Math.min(1, offsetX / width));

            var t = filteredTracks[currentIndex];
            if (!t) return;
            var duration = player.getDuration();
            var startTime = Number(t.start) || 0;
            var endTime = (t && t.end && Number(t.end) > startTime) ? Number(t.end) : duration;

            var targetTime = startTime + ((endTime - startTime) * percentage);
            player.seekTo(targetTime, true);
        }};

        window.toggleShuffle = function() {{
            isShuffle = !isShuffle;
            var btn = document.getElementById('shuffle-toggle');
            if (isShuffle) {{
                btn.classList.add('active');
            }} else {{
                btn.classList.remove('active');
            }}
        }};

        window.playNext = function() {{
            if (filteredTracks.length === 0) return;

            if (isShuffle && filteredTracks.length > 1) {{
                var nextIndex;
                do {{
                    nextIndex = Math.floor(Math.random() * filteredTracks.length);
                }} while (nextIndex === currentIndex);
                loadTrack(nextIndex);
            }} else {{
                if (currentIndex < filteredTracks.length - 1) {{
                    loadTrack(currentIndex + 1);
                }}
            }}
        }};

        if (!window.ytApiLoaded) {{
            var tag = document.createElement('script');
            tag.src = "https://www.youtube.com/iframe_api";
            document.getElementsByTagName('script')[0].parentNode.insertBefore(tag, null);
            window.ytApiLoaded = true;
        }}

        window.onYouTubeIframeAPIReady = function() {{
            isYtReady = true;
            setupFilters();
            if (filteredTracks.length > 0) {{
                loadTrack(currentIndex >= 0 ? currentIndex : 0);
            }} else {{
                updateEmptyState();
            }}
            if (!window.playbackMonitorTimer) {{
                window.playbackMonitorTimer = setInterval(monitorPlayback, 800);
            }}
        }};

        function monitorPlayback() {{
            if (!player || typeof player.getCurrentTime !== 'function') return;
            var state = player.getPlayerState();
            if (state === YT.PlayerState.PLAYING || state === YT.PlayerState.BUFFERING) {{
                var currentTime = player.getCurrentTime();
                var t = filteredTracks[currentIndex];
                if (!t) return;
                var startTime = Number(t.start) || 0;
                var endTime = (t && t.end) ? Number(t.end) : player.getDuration();

                if (endTime > 0 && endTime > startTime) {{
                    var totalDuration = endTime - startTime;
                    var currentPos = currentTime - startTime;
                    var progress = Math.max(0, Math.min(100, (currentPos / totalDuration) * 100));

                    document.getElementById('timer-bar').style.width = progress + "%";

                    var remaining = Math.max(0, Math.floor(endTime - currentTime));
                    document.getElementById('timer-label').innerText = "NEXT IN: " + remaining + "s";

                    if (remaining <= 0.8 && (Date.now() - trackStartTime > 3000)) {{
                        playNext();
                    }}
                }} else {{
                    document.getElementById('timer-label').innerText = "LIVE / CALIBRATING...";
                }}
            }}
        }}

        window.loadTrack = function(index) {{
            if (filteredTracks.length === 0 || index < 0 || index >= filteredTracks.length) {{
                updateEmptyState();
                return;
            }}

            currentIndex = index;
            var t = filteredTracks[index];
            var startSec = Number(t.start) || 0;
            currentKey = (t.video_id || "") + "_" + startSec;
            trackStartTime = Date.now();

            document.getElementById('song-title').innerText = t.title || "Untitled";
            document.getElementById('artist-name').innerText = t.artist || "";
            document.getElementById('stream-name').innerText = t.stream_title ? ("SOURCE: " + t.stream_title) : "";
            document.getElementById('stream-date').innerText = t.date_short || "";

            if (isYtReady && window.YT && window.YT.Player && t.video_id) {{
                if (!player) {{
                    player = new YT.Player('player', {{
                        height: '100%',
                        width: '100%',
                        videoId: t.video_id,
                        playerVars: {{ 'start': startSec, 'autoplay': 1, 'controls': 1, 'rel': 0 }},
                        events: {{
                            'onStateChange': (e) => {{
                                if (e.data == YT.PlayerState.ENDED) playNext();
                            }}
                        }}
                    }});
                }} else if (typeof player.loadVideoById === 'function') {{
                    player.loadVideoById({{ videoId: t.video_id, startSeconds: startSec }});
                }}
            }} else {{
                document.getElementById('timer-label').innerText = "READY";
            }}
            renderPlaylist();
        }};

        window.openSourceVideo = function() {{
            var t = filteredTracks[currentIndex];
            if (t && t.video_id) {{
                var startSec = Number(t.start) || 0;
                var url = "https://www.youtube.com/watch?v=" + t.video_id + "&t=" + startSec + "s";
                window.open(url, '_blank');
            }}
        }};

        window.toggleSelect = function() {{
            var wrapper = document.getElementById('stream-select-wrapper');
            wrapper.classList.toggle('open');
            document.getElementById('sort-select-wrapper').classList.remove('open');
        }};

        window.toggleSortSelect = function() {{
            var wrapper = document.getElementById('sort-select-wrapper');
            wrapper.classList.toggle('open');
            document.getElementById('stream-select-wrapper').classList.remove('open');
        }};

        window.selectOption = function(val, text) {{
            currentFilterVal = val;
            document.getElementById('selected-stream-text').innerText = text;
            var options = document.querySelectorAll('#stream-options-container .custom-option');
            options.forEach(opt => opt.classList.remove('selected'));
            if (event && event.currentTarget) {{
                event.currentTarget.classList.add('selected');
            }}
            applyFilters();
            document.getElementById('stream-select-wrapper').classList.remove('open');
            if (event) event.stopPropagation();
        }};

        window.selectSortOption = function(val, text) {{
            document.getElementById('selected-sort-text').innerText = text;
            var options = document.querySelectorAll('#sort-options-container .custom-option');
            options.forEach(opt => opt.classList.remove('selected'));
            if (event && event.currentTarget) {{
                event.currentTarget.classList.add('selected');
            }}
            sortTracks(val);
            document.getElementById('sort-select-wrapper').classList.remove('open');
            if (event) event.stopPropagation();
        }};

        window.sortTracks = function(type) {{
            sortArrayInPlace(allTracks, type);
            applyFilters();
        }};

        function normalizeText(str) {{
            return String(str || "")
                .normalize("NFKC")
                .toLowerCase()
                .replace(/[\s\u3000]+/g, " ")
                .trim();
        }}

        function applyFilters() {{
            var rawQ = document.getElementById('search-input') ? document.getElementById('search-input').value : "";
            var q = normalizeText(rawQ);
            var streamVal = currentFilterVal;

            filteredTracks = allTracks.filter(t => {{
                var titleNorm = normalizeText(t.title);
                var artistNorm = normalizeText(t.artist);

                var matchSearch = !q ||
                    titleNorm.includes(q) ||
                    artistNorm.includes(q);

                var streamKey = (t.date_short || "Unknown") + " │ " + (t.stream_title || "");
                var matchStream = (!streamVal || streamVal === "All") || (streamKey === streamVal);
                return matchSearch && matchStream;
            }});

            if (currentKey) {{
                var foundIndex = filteredTracks.findIndex(t => ((t.video_id || "") + "_" + (Number(t.start) || 0)) === currentKey);
                currentIndex = foundIndex >= 0 ? foundIndex : 0;
            }} else {{
                currentIndex = 0;
            }}

            if (filteredTracks.length > 0) {{
                var preview = filteredTracks[currentIndex] || filteredTracks[0];
                if (!currentKey) {{
                    document.getElementById('song-title').innerText = preview.title || "Untitled";
                    document.getElementById('artist-name').innerText = preview.artist || "";
                    document.getElementById('stream-date').innerText = preview.date_short || "";
                }}
            }} else {{
                updateEmptyState();
            }}

            window.requestAnimationFrame(() => {{
                renderPlaylist();
                var clearBtn = document.getElementById('clear-search');
                if (clearBtn) {{
                    clearBtn.style.display = q ? 'block' : 'none';
                }}
            }});
        }}

        function setupFilters() {{
            var container = document.getElementById('stream-options-container');
            if (!container) return;

            if (!filtersInitialized) {{
                var streamMap = new Map();
                allTracks.forEach(t => {{
                    var ds = String(t.date_short || "").trim();
                    var st = String(t.stream_title || "").trim();

                    // Unknown や空日付、ライブ一覧未突合（配信 (<video_id>)）をプルダウン選択肢から除外
                    if (!ds || ds === "Unknown" || !st || st.startsWith("配信 (")) return;

                    var key = ds + " │ " + st;
                    streamMap.set(key, true);
                }});

                Array.from(streamMap.keys()).sort().reverse().forEach(key => {{
                    var div = document.createElement('div');
                    div.className = 'custom-option';
                    div.innerText = key;
                    div.onclick = (e) => {{
                        e.stopPropagation();
                        selectOption(key, key);
                    }};
                    container.appendChild(div);
                }});

                var searchInput = document.getElementById('search-input');
                if (searchInput) {{
                    searchInput.addEventListener('input', (e) => {{
                        var clearBtn = document.getElementById('clear-search');
                        if (clearBtn) {{
                            clearBtn.style.display = e.target.value ? 'block' : 'none';
                        }}
                        if (debounceTimer) clearTimeout(debounceTimer);
                        debounceTimer = setTimeout(applyFilters, 150);
                    }});
                }}
                filtersInitialized = true;
            }}

            applyFilters();
        }}

        window.clearSearch = function() {{
            const input = document.getElementById('search-input');
            input.value = "";
            document.getElementById('clear-search').style.display = 'none';
            input.focus();
            applyFilters();
        }};

        function renderPlaylist() {{
            var container = document.getElementById('playlist-items');
            if (!container) return;
            var html = "";
            filteredTracks.forEach((item, i) => {{
                var startSec = Number(item.start) || 0;
                var itemKey = (item.video_id || "") + "_" + startSec;
                var isActive = (itemKey === currentKey);
                html += `<div onclick="loadTrack(${{i}})" class="playlist-row ${{isActive ? 'active-track' : ''}}">
                    <span class="track-index">${{i + 1}}</span>
                    <div class="track-info-container">
                        <span class="track-name">${{item.title}} / ${{item.artist}}</span>
                        <div class="track-details">
                            <div>${{item.date_short}}</div>
                            <div class="stream-title-sub">${{item.stream_title}}</div>
                        </div>
                    </div>
                </div>`;
            }});
            container.innerHTML = html + '<div style="height:120px;"></div>';
        }}

        window.togglePlayer = function() {{
            var playerSide = document.getElementById('player-side');
            var btn = document.getElementById('tgl-player-btn');
            if (isPlayerVisible) {{
                playerSide.style.display = 'none'; btn.innerText = 'SHOW PLAYER';
                if (!isPlaylistVisible) togglePlaylist();
            }} else {{
                playerSide.style.display = 'flex'; btn.innerText = 'HIDE PLAYER';
            }}
            isPlayerVisible = !isPlayerVisible;
        }};

        window.togglePlaylist = function() {{
            var pls = document.getElementById('playlist-side'); var ps = document.getElementById('player-side'); var btn = document.getElementById('show-list-btn');
            if (isPlaylistVisible) {{
                pls.style.display = 'none'; ps.style.flex = '0 0 100%'; ps.style.borderRight = 'none'; btn.style.display = 'block';
                if (!isPlayerVisible) togglePlayer();
            }} else {{
                pls.style.display = 'flex'; ps.style.flex = '0 0 65%'; ps.style.borderRight = '1px solid #1A0A23'; btn.style.display = 'none';
            }}
            isPlaylistVisible = !isPlaylistVisible;
        }};

        // 初期描画前に最新順でソートしてリスト表示
        sortArrayInPlace(allTracks, 'newest');
        setupFilters();
    </script>

    <style>
        * {{ box-sizing: border-box; }}
        .ctrl-btn {{ background-color: #1A0A23; color: #B287FD; border: 1px solid #7B1FA2; border-radius: 4px; font-size: 0.55rem; padding: 3px 6px; cursor: pointer; transition: 0.3s; font-family: 'Courier New', monospace; letter-spacing: 1px; }}
        .ctrl-btn:hover {{ border: 1px solid #B287FD; box-shadow: 0 0 10px #7B1FA2; color: #FFFFFF; }}
        #search-input:focus {{ border-color: #B287FD !important; box-shadow: 0 0 8px rgba(123, 31, 162, 0.5); }}
        .playlist-row {{ 
            display: flex; 
            align-items: flex-start; 
            padding: 12px 15px; 
            cursor: pointer; 
            border-bottom: 1px solid #0D0512; 
            margin-bottom: 2px; 
            border-radius: 4px; 
            transition: background 0.1s ease;
            background: #050505; 
        }}
        .playlist-row:hover .track-details {{ 
            max-height: 40px;
            opacity: 1; 
            margin-top: 4px; 
            transition-delay: 0.8s;
        }}
        .track-index {{ flex: 0 0 35px; font-size: 0.7rem; color: #4A148C; margin-top: 2px; font-family: 'Courier New', monospace; }}
        .track-name {{ font-size: 0.85rem; color: #D1C4E9; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; display: block; }}
        .active-track {{ background: #1A0A23 !important; border-left: 3px solid #B287FD; box-shadow: inset 0 0 10px rgba(123, 31, 162, 0.2); }}
        .active-track .track-index {{ color: #B287FD; text-shadow: 0 0 5px #7B1FA2; }}
        .active-track .track-name {{ color: #FFFFFF; font-weight: bold; }}
        .track-details {{ 
            font-size: 0.65rem; 
            max-height: 0; 
            opacity: 0; 
            overflow: hidden; 
            transition: max-height 0.2s ease-out, opacity 0.2s ease-out 0.8s;
            color: #9575CD; 
        }}
        .playlist-row:hover .track-details {{ max-height: 120px; opacity: 1; margin-top: 6px; }}
        .stream-title-sub {{ color: #7B1FA2; opacity: 0.8; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; transition: 0.2s; }}
        .playlist-row:hover .stream-title-sub {{ white-space: normal; color: #9575CD; }}
        .custom-select-wrapper {{ position: relative; width: 100%; user-select: none; }}
        .custom-select-trigger {{ padding: 10px 12px; background: #1A0A23; border: 1px solid #7B1FA2; border-radius: 6px; font-size: 0.75rem; color: #B287FD; cursor: pointer; display: flex; justify-content: space-between; align-items: center; min-height: 38px; }}
        .custom-options {{ position: absolute; top: 100%; left: 0; right: 0; background: #0D0512; border: 1px solid #7B1FA2; border-top: none; z-index: 100; display: none; max-height: 300px; overflow-y: auto; box-shadow: 0 10px 30px rgba(0,0,0,0.8); }}
        .open .custom-options {{ display: block; }}
        .custom-option {{ padding: 10px 12px; font-size: 0.75rem; color: #9575CD; cursor: pointer; border-bottom: 1px solid #1A0A23; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
        .custom-option:hover {{ background: #1A0A23; color: #FFFFFF; white-space: normal; overflow: visible; }}
        .custom-option.selected {{ color: #B287FD; background: #1A0A23; font-weight: bold; }}
        .arrow {{ width: 0; height: 0; border-left: 5px solid transparent; border-right: 5px solid transparent; border-top: 5px solid #4A148C; transition: 0.3s; }}
        .open .arrow {{ transform: rotate(180deg); border-top-color: #B287FD; }}
        #playlist-items::-webkit-scrollbar, .custom-options::-webkit-scrollbar {{ width: 10px; }}
        #playlist-items::-webkit-scrollbar-track, .custom-options::-webkit-scrollbar-track {{ background: #050505; }}
        #playlist-items::-webkit-scrollbar-thumb, .custom-options::-webkit-scrollbar-thumb {{ background: #4A148C; border-radius: 10px; border: 2px solid #050505;}}
        #playlist-items::-webkit-scrollbar-thumb:hover, .custom-options::-webkit-scrollbar-thumb:hover {{ background: #7B1FA2; }}
        #stream-name:hover {{
            color: #B287FD !important;
            text-decoration: underline;
        }}
        #clear-search:hover {{
            color: #B287FD !important;
            text-shadow: 0 0 5px #7B1FA2;
        }}
        #shuffle-toggle {{
            background: #1A0A23;
            border: 1px solid #7B1FA2;
            border-radius: 6px;
            width: 38px;
            height: 38px;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #7B1FA2;
            transition: 0.2s;
        }}
        #shuffle-toggle:hover {{
            border-color: #B287FD;
            color: #B287FD;
        }}
        #shuffle-toggle.active {{
            background: #4A148C;
            border-color: #B287FD;
            color: #FFFFFF;
        }}
    </style>
    """
    return components.html(html_code, height=900)