import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="BONDA 챗봇", page_icon="📖", layout="centered")

st.markdown("""
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css');
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600&display=swap');

:root {
    --bg:            #F5F4F3;
    --surface:       #FCFCFB;
    --surface-2:     #FDFDFD;
    --white:         #ffffff;
    --border:        #C3C3C3;
    --border-light:  rgba(195,195,195,0.35);
    --brown-dark:    #392E2E;
    --brown-mid:     #524545;
    --brown-light:   #695B5B;
    --brown-muted:   #9C8C8C;
    --pink:          #DD9797;
    --blue:          #90B7D5;
    --green:         #85C88E;
    --pink-soft:     rgba(221,151,151,0.13);
    --blue-soft:     rgba(144,183,213,0.13);
    --green-soft:    rgba(133,200,142,0.13);
}
* { font-family: 'Pretendard', sans-serif !important; }
.stApp { background-color: var(--bg); }
.main .block-container {
    background-color: var(--surface);
    border-radius: 20px;
    padding: 2.5rem 2.8rem 2rem;
    max-width: 800px;
    box-shadow: 0 4px 32px rgba(57,46,46,0.07);
    border: 1px solid var(--border-light);
}
.bonda-logo {
    font-family: 'Noto Serif KR', serif !important;
    font-size: 1.7rem; font-weight: 500;
    color: var(--brown-dark); letter-spacing: 0.08em;
}
.bonda-subtitle {
    font-size: 0.8rem; font-weight: 400;
    color: var(--brown-muted); letter-spacing: 0.04em; vertical-align: middle;
}
.bonda-header {
    display: flex; align-items: center; gap: 10px;
    padding-bottom: 12px; border-bottom: 1.5px solid var(--border-light); margin-bottom: 4px;
}
.bonda-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--pink); display: inline-block; }
h1 { display: none !important; }
p, .stMarkdown p { color: var(--brown-light); font-size: 0.875rem; line-height: 1.75; font-weight: 300; }

/* 칩 공통 기본 */
.chip-wrap button {
    border-radius: 100px !important;
    font-size: 0.83rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.02em !important;
    width: auto !important;
    transition: all 0.18s ease !important;
    padding: 0.38rem 1.1rem !important;
}
.chip-wrap button p {
    display: flex !important;
    align-items: center !important;
    gap: 6px !important;
    margin: 0 !important;
}
.chip-label {
    font-size: 0.72rem; font-weight: 500;
    color: var(--brown-muted); letter-spacing: 0.06em;
    display: block; margin-bottom: 10px;
}
.topic-banner {
    display: flex; align-items: center; gap: 8px;
    padding: 9px 14px; border-radius: 10px;
    font-size: 0.82rem; font-weight: 400;
    margin: 10px 0 2px;
}
.topic-banner-book  { background: var(--pink-soft);  color: var(--pink);  border: 1px solid rgba(221,151,151,0.3); }
.topic-banner-store { background: var(--blue-soft);  color: var(--blue);  border: 1px solid rgba(144,183,213,0.3); }
.topic-banner-etc   { background: var(--green-soft); color: var(--green); border: 1px solid rgba(133,200,142,0.3); }

/* 사이드바 */
[data-testid="stSidebar"] { background-color: var(--white) !important; border-right: 1px solid var(--border-light); }
[data-testid="stSidebar"] .stMarkdown h2 {
    font-family: 'Noto Serif KR', serif !important;
    color: var(--brown-dark) !important; font-size: 1rem !important; font-weight: 500 !important;
}
[data-testid="stSidebar"] p, [data-testid="stSidebar"] li {
    color: var(--brown-light) !important; font-size: 0.83rem !important; font-weight: 300 !important;
}
[data-testid="stSidebar"] hr { border-color: var(--border-light) !important; }
.sidebar-menu-item {
    display: flex; align-items: center; gap: 10px;
    padding: 8px 12px; border-radius: 10px; margin-bottom: 4px;
    font-size: 0.83rem; color: var(--brown-mid); font-weight: 400;
}
.sidebar-tag {
    display: inline-block; font-size: 0.68rem; font-weight: 500;
    padding: 2px 8px; border-radius: 20px; margin-right: 2px;
}
.tag-pink  { background: var(--pink-soft);  color: var(--pink); }
.tag-blue  { background: var(--blue-soft);  color: var(--blue); }
.tag-green { background: var(--green-soft); color: var(--green); }
[data-testid="stSidebar"] .stButton button {
    background-color: transparent !important; color: var(--brown-mid) !important;
    border: 1px solid var(--border) !important; border-radius: 10px !important;
    font-size: 0.82rem !important; font-weight: 400 !important;
    padding: 0.45rem 1rem !important; width: 100% !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background-color: var(--pink-soft) !important;
    border-color: var(--pink) !important; color: var(--pink) !important;
}

/* 입력창 */
.stTextInput label { color: var(--brown-mid) !important; font-size: 0.82rem !important; font-weight: 500 !important; }
.stTextInput input {
    background-color: var(--surface-2) !important; border: 1px solid var(--border) !important;
    border-radius: 10px !important; color: var(--brown-dark) !important; font-size: 0.875rem !important;
}
.stTextInput input:focus { border-color: var(--brown-mid) !important; box-shadow: 0 0 0 3px rgba(82,69,69,0.08) !important; }
.stChatInput textarea {
    background-color: var(--white) !important; border: 1.5px solid var(--border) !important;
    border-radius: 14px !important; color: var(--brown-dark) !important;
    font-size: 0.875rem !important; font-weight: 300 !important;
}
.stChatInput textarea:focus { border-color: var(--brown-mid) !important; box-shadow: 0 0 0 3px rgba(82,69,69,0.07) !important; }

/* 아바타 제거 & 채팅 버블 */
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"] { display: none !important; }
[data-testid="stChatMessage"] {
    border-radius: 14px !important; padding: 1rem 1.2rem !important;
    margin-bottom: 8px !important; border: 1px solid var(--border-light) !important; gap: 0 !important;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])    { background-color: var(--bg) !important; }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) { background-color: var(--white) !important; }
[data-testid="stChatMessageContent"] { font-size: 0.88rem !important; line-height: 1.8 !important; color: var(--brown-dark) !important; font-weight: 300 !important; }
.msg-label { font-size: 0.7rem; font-weight: 600; letter-spacing: 0.08em; margin-bottom: 4px; display: block; }
.msg-label-bonda { color: var(--pink); }
.msg-label-user  { color: var(--brown-muted); }
.stAlert { background-color: var(--blue-soft) !important; border: 1px solid rgba(144,183,213,0.4) !important; border-radius: 12px !important; color: var(--brown-mid) !important; }
hr { border-color: var(--border-light) !important; }
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 10px; }
</style>
""", unsafe_allow_html=True)


# ── 헤더 ──────────────────────────────────────────────────────
st.markdown("""
<div class="bonda-header">
    <span class="bonda-logo">BONDA</span>
    <span class="bonda-dot"></span>
    <span class="bonda-subtitle">도서 큐레이션 챗봇</span>
</div>
<p style="margin-top:6px;margin-bottom:4px;">책을 발견하고, 나를 수집해가는 — 본다와 함께 오늘의 책을 찾아보세요.</p>
""", unsafe_allow_html=True)


# ── 사이드바 ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## BONDA")
    st.markdown("""
<div class="sidebar-menu-item">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#695B5B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
    책 추천받기
</div>
<div class="sidebar-menu-item">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#695B5B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
    도서 정보 검색
</div>
<div class="sidebar-menu-item">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#695B5B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
    서점 이용 안내
</div>
<div class="sidebar-menu-item">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#695B5B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
    신간 & 베스트셀러
</div>
<br/>
<div style="padding:0 4px;">
    <p style="font-size:0.72rem;color:#9C8C8C;margin-bottom:8px;font-weight:400;">카테고리</p>
    <span class="sidebar-tag tag-pink">작가/출판사</span>
    <span class="sidebar-tag tag-blue">독립서점</span>
    <span class="sidebar-tag tag-green">테마</span>
</div>
""", unsafe_allow_html=True)
    st.divider()
    if st.button("대화 초기화"):
        st.session_state.messages = []
        st.session_state.selected_topic = None
        st.rerun()
    st.markdown("<p style='font-size:0.72rem;color:#C3C3C3;text-align:center;margin-top:12px;'>Powered by OpenAI GPT-3.5</p>", unsafe_allow_html=True)


# ── 세션 초기화 ───────────────────────────────────────────────
if "messages"       not in st.session_state: st.session_state.messages = []
if "selected_topic" not in st.session_state: st.session_state.selected_topic = None

TOPICS = {
    "책":  {"key": "book",  "banner_class": "topic-banner-book",  "desc": "책 · 도서 추천 모드",      "system_hint": "사용자는 책과 도서에 대해 이야기하고 싶어합니다. 책 추천, 줄거리, 작가 정보에 집중하세요.", "placeholder": "어떤 책을 찾고 계신가요?"},
    "서점": {"key": "store", "banner_class": "topic-banner-store", "desc": "서점 · 구매 안내 모드",    "system_hint": "사용자는 서점 이용 방법, 독립서점, 도서 구매 팁에 대해 궁금해합니다.",                   "placeholder": "서점에 대해 무엇이든 물어보세요."},
    "기타": {"key": "etc",   "banner_class": "topic-banner-etc",   "desc": "독서 · 자유 대화 모드",    "system_hint": "사용자는 독서 습관, 북클럽, 독서 관련 자유 주제로 이야기하고 싶어합니다.",                "placeholder": "독서에 관한 무엇이든 이야기해요."},
}

# SVG 경로 정의
SVG_PATHS = {
    "book":  "<path d='M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z'/><path d='M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z'/>",
    "store": "<path d='M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'/><polyline points='9 22 9 12 15 12 15 22'/>",
    "etc":   "<polygon points='12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2'/>",
}

CHIP_COLORS = {
    "book":  {"color": "#DD9797", "bg": "rgba(221,151,151,0.13)", "border": "rgba(221,151,151,0.5)"},
    "store": {"color": "#90B7D5", "bg": "rgba(144,183,213,0.13)", "border": "rgba(144,183,213,0.5)"},
    "etc":   {"color": "#85C88E", "bg": "rgba(133,200,142,0.13)", "border": "rgba(133,200,142,0.5)"},
}

# ── 칩 렌더링 ─────────────────────────────────────────────────
st.markdown("<span class='chip-label'>어떤 주제로 이야기할까요?</span>", unsafe_allow_html=True)

col1, col2, col3, _ = st.columns([1.1, 1.1, 1.1, 3])
chip_cols = [col1, col2, col3]
topic_list = list(TOPICS.items())

for i, col in enumerate(chip_cols):
    with col:
        label, data = topic_list[i]
        st.markdown('<div class="chip-wrap">', unsafe_allow_html=True)
        if st.button(label, key=f"chip_{i}"):
            st.session_state.selected_topic = None if st.session_state.selected_topic == data["key"] else data["key"]
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ── JS: 칩 아이콘 & 컬러 주입 ────────────────────────────────
selected_key = st.session_state.selected_topic or ""
svg_paths_js = str(SVG_PATHS).replace("'", '"')
chip_colors_js = str(CHIP_COLORS).replace("'", '"').replace("True", "true").replace("False", "false")

st.markdown(f"""
<script>
(function() {{
    var SVG_PATHS  = {svg_paths_js};
    var CHIP_COLORS = {chip_colors_js};
    var CHIP_LABELS = {{"책": "book", "서점": "store", "기타": "etc"}};
    var selected = "{selected_key}";

    function applyChipStyles() {{
        var buttons = document.querySelectorAll('button');
        buttons.forEach(function(btn) {{
            var p = btn.querySelector('p');
            if (!p) return;
            var txt = p.innerText.trim();
            var key = CHIP_LABELS[txt];
            if (!key) return;

            var c = CHIP_COLORS[key];
            var isActive = selected === key;
            var fgColor  = isActive ? 'white' : c.color;

            btn.style.setProperty('background-color', isActive ? c.color : c.bg, 'important');
            btn.style.setProperty('color', fgColor, 'important');
            btn.style.setProperty('border', '1.5px solid ' + (isActive ? c.color : c.border), 'important');
            btn.style.setProperty('border-radius', '100px', 'important');

            p.style.display = 'flex';
            p.style.alignItems = 'center';
            p.style.gap = '6px';

            var existing = p.querySelector('svg');
            if (existing) {{
                existing.setAttribute('stroke', fgColor);
            }} else {{
                var ns  = 'http://www.w3.org/2000/svg';
                var svg = document.createElementNS(ns, 'svg');
                svg.setAttribute('viewBox', '0 0 24 24');
                svg.setAttribute('width',  '14');
                svg.setAttribute('height', '14');
                svg.setAttribute('fill',   'none');
                svg.setAttribute('stroke', fgColor);
                svg.setAttribute('stroke-width',    '1.5');
                svg.setAttribute('stroke-linecap',  'round');
                svg.setAttribute('stroke-linejoin', 'round');
                svg.style.flexShrink = '0';
                svg.innerHTML = SVG_PATHS[key];
                p.insertBefore(svg, p.firstChild);
            }}
        }});
    }}

    setTimeout(applyChipStyles, 200);
    setTimeout(applyChipStyles, 600);
    setTimeout(applyChipStyles, 1400);
}})();
</script>
""", unsafe_allow_html=True)


# ── 선택 배너 ─────────────────────────────────────────────────
selected_topic_data = None
for label, data in TOPICS.items():
    if data["key"] == st.session_state.selected_topic:
        selected_topic_data = data
        st.markdown(f"""
<div class="topic-banner {data['banner_class']}">
    <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
    <span><b>{data['desc']}</b>로 대화를 시작합니다.</span>
</div>""", unsafe_allow_html=True)
        break


# ── 시스템 프롬프트 ───────────────────────────────────────────
BASE_PROMPT = "당신은 독립출판 도서 큐레이션 서비스 'BONDA(본다)'의 AI 챗봇입니다. 사용자의 취향에 맞는 책을 섬세하게 추천하고, 도서 정보와 서점 안내를 제공합니다. 따뜻하고 감성적인 말투로, 간결하게, 한국어로 답합니다."

def get_system_prompt():
    if selected_topic_data:
        return BASE_PROMPT + f"\n\n[현재 모드] {selected_topic_data['system_hint']}"
    return BASE_PROMPT


# ── API 키 & 채팅 ─────────────────────────────────────────────
openai_api_key = st.text_input("OpenAI API 키", type="password")

if not openai_api_key:
    st.info("계속하려면 OpenAI API 키를 입력해주세요.")
else:
    client = OpenAI(api_key=openai_api_key)

    if not st.session_state.messages:
        with st.chat_message("assistant"):
            st.markdown("<span class='msg-label msg-label-bonda'>BONDA</span>안녕하세요 👋  **BONDA**입니다. 위에서 주제를 선택하고 편하게 말씀해 주세요.", unsafe_allow_html=True)

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            label = "<span class='msg-label msg-label-bonda'>BONDA</span>" if message["role"] == "assistant" else "<span class='msg-label msg-label-user'>나</span>"
            st.markdown(f"{label}{message['content']}", unsafe_allow_html=True)

    placeholder = selected_topic_data["placeholder"] if selected_topic_data else "주제를 선택하고 질문해 보세요 ↑"

    if prompt := st.chat_input(placeholder):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(f"<span class='msg-label msg-label-user'>나</span>{prompt}", unsafe_allow_html=True)

        stream = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": get_system_prompt()},
                *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
            ],
            stream=True,
        )
        with st.chat_message("assistant"):
            st.markdown("<span class='msg-label msg-label-bonda'>BONDA</span>", unsafe_allow_html=True)
            response = st.write_stream(stream)
        st.session_state.messages.append({"role": "assistant", "content": response})
