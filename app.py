import streamlit as st
import random
import json
from datetime import datetime

# ─── 페이지 설정 ───────────────────────────────────────────────
st.set_page_config(
    page_title="⛏️ Streamcraft",
    page_icon="⛏️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── 마인크래프트 스타일 CSS ───────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

/* 전체 배경 */
.stApp {
    background-color: #1a1a2e;
    background-image:
        linear-gradient(rgba(255,255,255,0.02) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.02) 1px, transparent 1px);
    background-size: 32px 32px;
}

/* 폰트 전체 적용 */
html, body, [class*="css"] {
    font-family: 'Press Start 2P', monospace !important;
}

/* 제목 */
h1, h2, h3 {
    font-family: 'Press Start 2P', monospace !important;
    color: #55ff55 !important;
    text-shadow: 3px 3px 0px #1a6b1a, -1px -1px 0px #003300;
    letter-spacing: 1px;
}

/* 버튼 스타일 */
.stButton > button {
    font-family: 'Press Start 2P', monospace !important;
    background-color: #5a5a5a !important;
    color: #ffffff !important;
    border: 3px solid #8a8a8a !important;
    border-radius: 0px !important;
    box-shadow: inset -3px -3px 0px #2a2a2a, inset 3px 3px 0px #9a9a9a !important;
    text-shadow: 2px 2px 0px #000 !important;
    transition: all 0.1s !important;
    font-size: 10px !important;
    padding: 0.5rem 1rem !important;
}
.stButton > button:hover {
    background-color: #7a7a7a !important;
    transform: scale(1.05) !important;
}
.stButton > button:active {
    box-shadow: inset 3px 3px 0px #2a2a2a, inset -3px -3px 0px #9a9a9a !important;
    transform: scale(0.97) !important;
}

/* 슬라이더 */
.stSlider > div > div > div > div {
    background-color: #55ff55 !important;
}

/* 사이드바 */
[data-testid="stSidebar"] {
    background-color: #2a1f1a !important;
    border-right: 4px solid #8B6914 !important;
}
[data-testid="stSidebar"] * {
    color: #ffdd99 !important;
}

/* selectbox */
.stSelectbox > div > div {
    background-color: #3a3a3a !important;
    border: 2px solid #888 !important;
    border-radius: 0 !important;
    color: #fff !important;
    font-family: 'Press Start 2P', monospace !important;
    font-size: 10px !important;
}

/* 메트릭 카드 */
[data-testid="metric-container"] {
    background-color: #2d2d2d !important;
    border: 3px solid #555 !important;
    border-radius: 0 !important;
    padding: 10px !important;
    box-shadow: inset -2px -2px 0 #111, inset 2px 2px 0 #888 !important;
}
[data-testid="stMetricValue"] {
    color: #ffdd00 !important;
    font-family: 'Press Start 2P', monospace !important;
    font-size: 18px !important;
}
[data-testid="stMetricLabel"] {
    color: #aaaaaa !important;
    font-family: 'Press Start 2P', monospace !important;
    font-size: 8px !important;
}

/* 진행도바 */
.stProgress > div > div > div {
    background-color: #55ff55 !important;
}

/* 텍스트 인풋 */
.stTextInput > div > div > input {
    background-color: #1a1a1a !important;
    color: #ffffff !important;
    border: 2px solid #555 !important;
    border-radius: 0 !important;
    font-family: 'Press Start 2P', monospace !important;
    font-size: 10px !important;
}

/* 인포 박스 */
.stInfo {
    background-color: #1a3a4a !important;
    border: 2px solid #4488aa !important;
    border-radius: 0 !important;
}
.stSuccess {
    background-color: #1a3a1a !important;
    border: 2px solid #44aa44 !important;
    border-radius: 0 !important;
}
.stWarning {
    background-color: #3a2a00 !important;
    border: 2px solid #aaaa00 !important;
    border-radius: 0 !important;
}
.stError {
    background-color: #3a1a1a !important;
    border: 2px solid #aa4444 !important;
    border-radius: 0 !important;
}

/* 구분선 */
hr {
    border-color: #555 !important;
}

/* 블록 그리드 */
.block-grid {
    display: grid;
    gap: 2px;
    padding: 8px;
    background: #1a1a1a;
    border: 4px solid #555;
    image-rendering: pixelated;
    width: fit-content;
    margin: auto;
}

.block-cell {
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    cursor: pointer;
    border: 2px solid rgba(0,0,0,0.4);
    box-shadow: inset -2px -2px 0 rgba(0,0,0,0.5), inset 2px 2px 0 rgba(255,255,255,0.15);
    transition: filter 0.1s;
    image-rendering: pixelated;
}

.block-cell:hover {
    filter: brightness(1.3);
    border-color: #fff;
}

.inventory-slot {
    width: 52px;
    height: 52px;
    background: #3c3c3c;
    border: 3px solid #888;
    box-shadow: inset -2px -2px 0 #1a1a1a, inset 2px 2px 0 #999;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    cursor: pointer;
    position: relative;
}

.inventory-slot.selected {
    border-color: #fff;
    background: #555;
    box-shadow: inset -2px -2px 0 #333, inset 2px 2px 0 #bbb, 0 0 0 2px #ffff55;
}

.hotbar {
    display: flex;
    gap: 4px;
    justify-content: center;
    padding: 8px;
    background: rgba(0,0,0,0.6);
    border-radius: 0;
    margin: 10px auto;
    width: fit-content;
    border: 3px solid #666;
}

.health-bar span { font-size: 18px; }
.hunger-bar span { font-size: 18px; }

.pixel-banner {
    font-family: 'Press Start 2P', monospace;
    color: #ffdd00;
    text-shadow: 3px 3px 0 #8a7000, -1px -1px 0 #000;
    font-size: 28px;
    text-align: center;
    padding: 20px;
    background: linear-gradient(180deg, #1a3a1a 0%, #2a4a2a 100%);
    border: 4px solid #3d7a3d;
    box-shadow: inset 0 0 20px rgba(0,150,0,0.2);
    letter-spacing: 2px;
}

.craft-slot {
    width: 60px; height: 60px;
    background: #4a4a4a;
    border: 3px solid #777;
    display: flex; align-items: center; justify-content: center;
    font-size: 28px;
    box-shadow: inset -2px -2px 0 #222, inset 2px 2px 0 #999;
}

.craft-result {
    width: 70px; height: 70px;
    background: #3d3d1a;
    border: 4px solid #aaaa00;
    display: flex; align-items: center; justify-content: center;
    font-size: 34px;
    box-shadow: inset -2px -2px 0 #111, inset 2px 2px 0 #bbb;
}

</style>
""", unsafe_allow_html=True)


# ─── 상태 초기화 ───────────────────────────────────────────────
GRID_SIZE = 10

BLOCKS = {
    "🟩": {"name": "잔디 블록", "color": "#3d7a3d", "weight": 30},
    "🟫": {"name": "흙 블록",   "color": "#7a5a3d", "weight": 25},
    "⬛": {"name": "돌 블록",   "color": "#555555", "weight": 20},
    "🔵": {"name": "물 블록",   "color": "#1a4a8a", "weight": 10},
    "🟡": {"name": "모래 블록", "color": "#c8b04a", "weight": 8},
    "🌲": {"name": "나무 블록", "color": "#2d5a1a", "weight": 5},
    "💎": {"name": "다이아몬드","color": "#00c8c8", "weight": 1},
    "🔴": {"name": "레드스톤",  "color": "#8a0000", "weight": 1},
}

RECIPES = {
    ("🟩","🟩","🟫"): ("🪵", "판자"),
    ("⬛","⬛","⬛"): ("🪨", "돌 도구"),
    ("💎","💎","💎"): ("⚔️", "다이아 검"),
    ("🔵","🟩","🌲"): ("🏝️", "섬 블록"),
    ("🟡","🟡","🟡"): ("🏜️", "사막 블록"),
}

def init_state():
    if "grid" not in st.session_state:
        block_list = list(BLOCKS.keys())
        weights = [BLOCKS[b]["weight"] for b in block_list]
        st.session_state.grid = [
            [random.choices(block_list, weights=weights, k=1)[0]
             for _ in range(GRID_SIZE)]
            for _ in range(GRID_SIZE)
        ]
    if "selected_block" not in st.session_state:
        st.session_state.selected_block = "🟩"
    if "inventory" not in st.session_state:
        st.session_state.inventory = {b: random.randint(2, 15) for b in BLOCKS}
    if "health" not in st.session_state:
        st.session_state.health = 20
    if "hunger" not in st.session_state:
        st.session_state.hunger = 20
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "log" not in st.session_state:
        st.session_state.log = []
    if "craft_slots" not in st.session_state:
        st.session_state.craft_slots = [""] * 3
    if "day" not in st.session_state:
        st.session_state.day = 1
    if "seed" not in st.session_state:
        st.session_state.seed = random.randint(1000, 9999)

def add_log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    st.session_state.log.insert(0, f"[{ts}] {msg}")
    if len(st.session_state.log) > 8:
        st.session_state.log.pop()

init_state()

# ─── 사이드바 ─────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⛏️ STREAMCRAFT")
    st.markdown("---")

    # 플레이어 상태
    st.markdown("### 👤 플레이어")
    hp = st.session_state.health
    hunger = st.session_state.hunger

    hearts = "❤️" * (hp // 2) + ("💔" if hp % 2 else "") + "🖤" * ((20 - hp) // 2)
    food   = "🍗" * (hunger // 2) + ("🍖" if hunger % 2 else "") + "⬜" * ((20 - hunger) // 2)

    st.markdown(f'<div class="health-bar">{hearts}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hunger-bar">{food}</div>', unsafe_allow_html=True)
    st.progress(hp / 20, text=f"체력 {hp}/20")
    st.progress(hunger / 20, text=f"허기 {hunger}/20")

    st.markdown("---")
    st.markdown(f"**🌍 월드 씨드:** `{st.session_state.seed}`")
    st.markdown(f"**☀️ 날짜:** Day {st.session_state.day}")
    st.markdown(f"**🏆 점수:** {st.session_state.score}")

    st.markdown("---")
    st.markdown("### 🌙 시간 조작")
    if st.button("➡️ 다음 날"):
        st.session_state.day += 1
        st.session_state.hunger = max(0, st.session_state.hunger - random.randint(1,3))
        if st.session_state.hunger == 0:
            st.session_state.health = max(0, st.session_state.health - 2)
        add_log(f"Day {st.session_state.day} 시작!")
        st.rerun()

    if st.button("🍖 음식 먹기"):
        if st.session_state.hunger < 20:
            st.session_state.hunger = min(20, st.session_state.hunger + 4)
            st.session_state.score += 2
            add_log("냠냠! 배가 채워졌다 🍖")
        else:
            add_log("배가 이미 가득 찼다!")
        st.rerun()

    if st.button("💊 체력 회복"):
        if st.session_state.hunger >= 10:
            healed = min(4, 20 - st.session_state.health)
            st.session_state.health = min(20, st.session_state.health + healed)
            st.session_state.hunger = max(0, st.session_state.hunger - 3)
            add_log(f"체력 {healed} 회복! ❤️")
        else:
            add_log("허기가 너무 높아 회복 불가!")
        st.rerun()

    st.markdown("---")
    if st.button("🔀 새 월드 생성"):
        for key in ["grid","inventory","health","hunger","score","log","craft_slots","day","seed"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

# ─── 메인 영역 ────────────────────────────────────────────────
st.markdown('<div class="pixel-banner">⛏️ STREAMCRAFT ⛏️</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

tabs = st.tabs(["🗺️ 월드", "🎒 인벤토리", "⚒️ 제작대", "📊 통계"])

# ── 탭 1: 월드 (블록 배치) ─────────────────────────────────
with tabs[0]:
    col_left, col_right = st.columns([3, 1])

    with col_left:
        st.markdown("### 🗺️ 탐험 월드")

        # 그리드 선택 블록 표시
        block_keys = list(BLOCKS.keys())
        sel_col = st.selectbox(
            "🎨 설치할 블록 선택",
            options=block_keys,
            format_func=lambda x: f"{x} {BLOCKS[x]['name']}",
            index=block_keys.index(st.session_state.selected_block),
        )
        st.session_state.selected_block = sel_col

        # 핫바 HTML
        hotbar_html = '<div class="hotbar">'
        for b in block_keys[:8]:
            count = st.session_state.inventory.get(b, 0)
            selected_class = "selected" if b == st.session_state.selected_block else ""
            hotbar_html += f'<div class="inventory-slot {selected_class}" title="{BLOCKS[b]["name"]}">{b}<span style="position:absolute;bottom:1px;right:3px;font-size:8px;color:#fff;font-family:monospace;">{count}</span></div>'
        hotbar_html += '</div>'
        st.markdown(hotbar_html, unsafe_allow_html=True)

        # 그리드 렌더
        grid_html = f'<div class="block-grid" style="grid-template-columns: repeat({GRID_SIZE}, 40px);">'
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                cell = st.session_state.grid[r][c]
                bg = BLOCKS[cell]["color"]
                cell_name = BLOCKS[cell]["name"]
                grid_html += f'<div class="block-cell" style="background:{bg};" title="({r},{c}) {cell_name}">{cell}</div>'
        grid_html += '</div>'
        st.markdown(grid_html, unsafe_allow_html=True)

        st.caption("※ 블록을 클릭하려면 아래 좌표 입력을 사용하세요!")

        # 좌표 입력으로 블록 설치
        st.markdown("---")
        st.markdown("#### 🔨 블록 설치 / 채굴")
        cc1, cc2, cc3 = st.columns(3)
        with cc1:
            row_in = st.number_input("행 (0~9)", 0, GRID_SIZE-1, 0, key="row_in")
        with cc2:
            col_in = st.number_input("열 (0~9)", 0, GRID_SIZE-1, 0, key="col_in")
        with cc3:
            action = st.selectbox("행동", ["🔨 설치", "⛏️ 채굴"])

        if st.button("✅ 실행"):
            r, c = int(row_in), int(col_in)
            if "설치" in action:
                sel = st.session_state.selected_block
                if st.session_state.inventory.get(sel, 0) > 0:
                    old = st.session_state.grid[r][c]
                    st.session_state.inventory[sel] -= 1
                    st.session_state.inventory[old] = st.session_state.inventory.get(old, 0) + 1
                    st.session_state.grid[r][c] = sel
                    st.session_state.score += 1
                    add_log(f"({r},{c})에 {sel} {BLOCKS[sel]['name']} 설치!")
                else:
                    add_log(f"{sel} 블록이 없다!")
            else:
                mined = st.session_state.grid[r][c]
                st.session_state.inventory[mined] = st.session_state.inventory.get(mined, 0) + 1
                empty_choices = ["🟫","⬛","🟫"]
                st.session_state.grid[r][c] = random.choice(empty_choices)
                st.session_state.score += 3
                st.session_state.hunger = max(0, st.session_state.hunger - 1)
                add_log(f"({r},{c})에서 {mined} 채굴! 허기 -1")
            st.rerun()

    with col_right:
        st.markdown("### 📋 활동 로그")
        if st.session_state.log:
            for entry in st.session_state.log:
                st.markdown(f'<p style="font-family:monospace;font-size:10px;color:#aaffaa;margin:2px 0;">{entry}</p>', unsafe_allow_html=True)
        else:
            st.info("아직 기록 없음")

        st.markdown("---")
        st.markdown("### 🌍 블록 분포")
        total_blocks = GRID_SIZE * GRID_SIZE
        block_counts = {}
        for row in st.session_state.grid:
            for cell in row:
                block_counts[cell] = block_counts.get(cell, 0) + 1
        for b, cnt in sorted(block_counts.items(), key=lambda x: -x[1]):
            pct = int(cnt / total_blocks * 100)
            st.markdown(f"{b} `{pct}%`")
            st.progress(cnt / total_blocks)

# ── 탭 2: 인벤토리 ───────────────────────────────────────────
with tabs[1]:
    st.markdown("### 🎒 인벤토리")

    inv_html = '<div style="display:flex;flex-wrap:wrap;gap:6px;padding:12px;background:#1a1a1a;border:4px solid #555;width:fit-content;">'
    for b, cnt in st.session_state.inventory.items():
        color = "#ffff55" if cnt > 10 else ("#aaaaaa" if cnt > 0 else "#555555")
        inv_html += f'''
        <div class="inventory-slot" title="{BLOCKS[b]["name"]}">
            {b}
            <span style="position:absolute;bottom:2px;right:4px;font-size:9px;color:{color};font-family:monospace;font-weight:bold;">{cnt}</span>
        </div>'''
    inv_html += '</div>'
    st.markdown(inv_html, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📦 블록 상세")
    inv_table = []
    for b, cnt in st.session_state.inventory.items():
        inv_table.append({
            "블록": b,
            "이름": BLOCKS[b]["name"],
            "보유량": cnt,
            "희귀도": "⭐⭐⭐" if BLOCKS[b]["weight"] <= 1 else ("⭐⭐" if BLOCKS[b]["weight"] <= 5 else "⭐"),
        })
    st.dataframe(inv_table, use_container_width=True, hide_index=True)

    if st.button("🎰 랜덤 블록 획득 (행운의 상자)"):
        block_list = list(BLOCKS.keys())
        weights = [BLOCKS[b]["weight"] for b in block_list]
        lucky = random.choices(block_list, weights=[1/w for w in weights], k=1)[0]
        amount = random.randint(1, 5)
        st.session_state.inventory[lucky] = st.session_state.inventory.get(lucky, 0) + amount
        st.session_state.score += 5
        add_log(f"행운의 상자! {lucky} {BLOCKS[lucky]['name']} x{amount} 획득!")
        st.rerun()

# ── 탭 3: 제작대 ─────────────────────────────────────────────
with tabs[2]:
    st.markdown("### ⚒️ 제작대")
    st.info("3개의 슬롯에 블록을 선택하면 자동으로 레시피를 찾습니다!")

    craft_cols = st.columns(3)
    for i in range(3):
        with craft_cols[i]:
            options = ["(없음)"] + list(BLOCKS.keys())
            choice = st.selectbox(
                f"슬롯 {i+1}",
                options=options,
                format_func=lambda x: x if x == "(없음)" else f"{x} {BLOCKS[x]['name']}",
                key=f"craft_{i}",
            )
            st.session_state.craft_slots[i] = "" if choice == "(없음)" else choice

    st.markdown("---")

    # 레시피 조회
    key = tuple(st.session_state.craft_slots)
    if all(key):  # 모두 선택됨
        if key in RECIPES:
            result_icon, result_name = RECIPES[key]
            st.success(f"✅ 레시피 발견! → **{result_icon} {result_name}**")
            craft_result_html = f'<div class="craft-result">{result_icon}</div>'
            st.markdown(craft_result_html, unsafe_allow_html=True)

            can_craft = all(
                st.session_state.inventory.get(b, 0) > 0
                for b in key
            )
            if can_craft:
                if st.button(f"🔨 {result_name} 제작하기!"):
                    for b in key:
                        st.session_state.inventory[b] -= 1
                    st.session_state.score += 20
                    add_log(f"✨ {result_icon} {result_name} 제작 완료!")
                    st.rerun()
            else:
                st.warning("재료가 부족합니다!")
        else:
            st.error("❌ 알 수 없는 레시피. 다른 조합을 시도해보세요!")
    else:
        st.markdown("슬롯을 모두 선택하면 레시피를 확인합니다.")

    st.markdown("---")
    st.markdown("### 📖 레시피 북")
    recipe_data = []
    for combo, (icon, name) in RECIPES.items():
        recipe_data.append({
            "재료 1": combo[0],
            "재료 2": combo[1],
            "재료 3": combo[2],
            "결과": f"{icon} {name}",
        })
    st.dataframe(recipe_data, use_container_width=True, hide_index=True)

# ── 탭 4: 통계 ───────────────────────────────────────────────
with tabs[3]:
    st.markdown("### 📊 플레이 통계")

    mc1, mc2, mc3, mc4 = st.columns(4)
    mc1.metric("🏆 총 점수", st.session_state.score)
    mc2.metric("☀️ 생존 일수", st.session_state.day)
    mc3.metric("❤️ 현재 체력", f"{st.session_state.health}/20")
    mc4.metric("🍗 현재 허기", f"{st.session_state.hunger}/20")

    st.markdown("---")
    st.markdown("### 🏅 업적")

    achievements = [
        ("⛏️ 첫 채굴", st.session_state.score >= 3, "블록을 처음 채굴했다!"),
        ("🏠 건축가", st.session_state.score >= 10, "블록을 10번 설치했다!"),
        ("💎 다이아 탐험가", st.session_state.inventory.get("💎", 0) >= 5, "다이아몬드 5개 보유!"),
        ("⚔️ 장인", any(b in RECIPES for b in [tuple(st.session_state.craft_slots)]), "첫 아이템 제작!"),
        ("☀️ 생존자", st.session_state.day >= 5, "5일 생존!"),
        ("🌟 전설", st.session_state.score >= 100, "점수 100 달성!"),
    ]

    for icon_name, unlocked, desc in achievements:
        col_a, col_b = st.columns([1, 4])
        with col_a:
            if unlocked:
                st.markdown(f"### ✅")
            else:
                st.markdown("### 🔒")
        with col_b:
            color = "#55ff55" if unlocked else "#666666"
            st.markdown(
                f'<p style="color:{color};font-family:monospace;font-size:13px;margin:0;">{icon_name}</p>'
                f'<p style="color:#aaaaaa;font-size:11px;margin:0;">{desc}</p>',
                unsafe_allow_html=True,
            )
