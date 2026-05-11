import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="BONDA 챗봇",
    page_icon="📖",
    layout="centered",
)

st.markdown("""
<style>
/* ── Pretendard 폰트 ── */
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css');
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600&display=swap');

/* ── CSS Variables ── */
:root {
    --bg:              #F5F4F3;
    --surface:         #FCFCFB;
    --surface-2:       #FDFDFD;
    --white:           #ffffff;
    --border:          #C3C3C3;
    --border-light:    rgba(195,195,195,0.35);

    --brown-dark:      #392E2E;
    --brown-mid:       #524545;
    --brown-light:     #695B5B;
    --brown-muted:     #9C8C8C;

    --pink:            #DD9797;
    --blue:            #90B7D5;
    --green:           #85C88E;

    --pink-soft:       rgba(221,151,151,0.13);
    --blue-soft:       rgba(144,183,213,0.13);
    --green-soft:      rgba(133,200,142,0.13);
}

/* ── 전체 ── */
* { font-family: 'Pretendard', sans-serif !important; }

.stApp {
    background-color: var(--bg);
}

.main .block-container {
    background-color: var(--surface);
    border-radius: 20px;
    padding: 2.5rem 2.8rem 2rem;
    max-width: 800px;
    box-shadow: 0 4px 32px rgba(57, 46, 46, 0.07);
    border: 1px solid var(--border-light);
}

/* ── BONDA 로고 타이틀 ── */
.bonda-logo {
    font-family: 'Noto Serif KR', serif !important;
    font-size: 1.7rem;
    font-weight: 500;
    color: var(--brown-dark);
    letter-spacing: 0.08em;
    display: inline-block;
    margin-right: 6px;
}
.bonda-subtitle {
    font-family: 'Pretendard', sans-serif !important;
    font-size: 0.8rem;
    font-weight: 400;
    color: var(--brown-muted);
    letter-spacing: 0.04em;
    vertical-align: middle;
}
.bonda-header {
    display: flex;
    align-items: center;
    gap: 10px;
    padding-bottom: 12px;
    border-bottom: 1.5px solid var(--border-light);
    margin-bottom: 4px;
}
.bonda-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--pink);
    display: inline-block;
    margin-bottom: 2px;
}

/* ── Streamlit h1 숨기기 (커스텀 헤더로 대체) ── */
h1 { display: none !important; }

/* ── 안내 텍스트 ── */
p, .stMarkdown p {
    color: var(--brown-light);
    font-size: 0.875rem;
    line-height: 1.75;
    font-weight: 300;
}

/* ── 사이드바 ── */
[data-testid="stSidebar"] {
    background-color: var(--white) !important;
    border-right: 1px solid var(--border-light);
}
[data-testid="stSidebar"] .stMarkdown h2 {
    font-family: 'Noto Serif KR', serif !important;
    color: var(--brown-dark) !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.06em;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: var(--brown-light) !important;
    font-size: 0.83rem !important;
    font-weight: 300 !important;
}
[data-testid="stSidebar"] hr {
    border-color: var(--border-light) !important;
}

/* 사이드바 메뉴 항목 */
.sidebar-menu-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 12px;
    border-radius: 10px;
    margin-bottom: 4px;
    font-size: 0.83rem;
    color: var(--brown-mid);
    font-weight: 400;
}
.sidebar-menu-item:hover { background: var(--bg); }
.sidebar-tag {
    display: inline-block;
    font-size: 0.68rem;
    font-weight: 500;
    padding: 2px 8px;
    border-radius: 20px;
    margin-right: 2px;
}
.tag-pink  { background: var(--pink-soft);  color: var(--pink); }
.tag-blue  { background: var(--blue-soft);  color: var(--blue); }
.tag-green { background: var(--green-soft); color: var(--green); }

/* ── 버튼 ── */
.stButton button {
    background-color: transparent !important;
    color: var(--brown-mid) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    font-size: 0.82rem !important;
    font-weight: 400 !important;
    padding: 0.45rem 1rem !important;
    transition: all 0.18s ease !important;
    width: 100% !important;
}
.stButton button:hover {
    background-color: var(--pink-soft) !important;
    border-color: var(--pink) !important;
    color: var(--pink) !important;
}

/* ── API 키 입력 ── */
.stTextInput label {
    color: var(--brown-mid) !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.02em;
}
.stTextInput input {
    background-color: var(--surface-2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--brown-dark) !important;
    font-size: 0.875rem !important;
    padding: 0.55rem 0.9rem !important;
}
.stTextInput input:focus {
    border-color: var(--brown-mid) !important;
    box-shadow: 0 0 0 3px rgba(82,69,69,0.08) !important;
}

/* ── 채팅 입력창 ── */
.stChatInput textarea {
    background-color: var(--white) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 14px !important;
    color: var(--brown-dark) !important;
    font-size: 0.875rem !important;
    font-weight: 300 !important;
    padding: 0.7rem 1rem !important;
}
.stChatInput textarea:focus {
    border-color: var(--brown-mid) !important;
    box-shadow: 0 0 0 3px rgba(82,69,69,0.07) !important;
}

/* ── 아바타 아이콘 완전히 제거 ── */
[data-testid="stChatMessageAvatarUser"],
[data-testid="stChatMessageAvatarAssistant"],
.stChatMessage [data-testid="chatAvatarIcon-user"],
.stChatMessage [data-testid="chatAvatarIcon-assistant"] {
    display: none !important;
}

/* ── 채팅 메시지 버블 ── */
[data-testid="stChatMessage"] {
    border-radius: 14px !important;
    padding: 1rem 1.2rem !important;
    margin-bottom: 8px !important;
    border: 1px solid var(--border-light) !important;
    gap: 0 !important;
}

/* 사용자 메시지 */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]),
.stChatMessage.user-message {
    background-color: var(--bg) !important;
}

/* 어시스턴트 메시지 */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]),
.stChatMessage.assistant-message {
    background-color: var(--white) !important;
}

[data-testid="stChatMessageContent"] {
    font-size: 0.88rem !important;
    line-height: 1.8 !important;
    color: var(--brown-dark) !important;
    font-weight: 300 !important;
}

/* ── 메시지 발신자 라벨 ── */
.msg-label {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    margin-bottom: 4px;
    display: block;
}
.msg-label-bonda { color: var(--pink); }
.msg-label-user  { color: var(--brown-muted); }

/* ── info 박스 ── */
.stAlert {
    background-color: var(--blue-soft) !important;
    border: 1px solid rgba(144,183,213,0.4) !important;
    border-radius: 12px !important;
    color: var(--brown-mid) !important;
    font-size: 0.85rem !important;
}

/* ── divider ── */
hr { border-color: var(--border-light) !important; }

/* ── 스크롤바 ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: var(--brown-muted); }
</style>
""", unsafe_allow_html=True)


# ── 커스텀 헤더 ───────────────────────────────────────────────
st.markdown("""
<div class="bonda-header">
    <span class="bonda-logo">BONDA</span>
    <span class="bonda-dot"></span>
    <span class="bonda-subtitle">도서 큐레이션 챗봇</span>
</div>
""", unsafe_allow_html=True)

st.markdown("<p style='margin-top:6px; margin-bottom:20px;'>책을 발견하고, 나를 수집해가는 — 본다와 함께 오늘의 책을 찾아보세요.</p>", unsafe_allow_html=True)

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
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#695B5B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
    서점 이용 안내
</div>
<div class="sidebar-menu-item">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#695B5B" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>
    신간 & 베스트셀러
</div>

<br/>
<div style="padding: 0 4px;">
    <p style="font-size:0.72rem; color:#9C8C8C; margin-bottom:8px; font-weight:400;">카테고리</p>
    <span class="sidebar-tag tag-pink">작가/출판사</span>
    <span class="sidebar-tag tag-blue">독립서점</span>
    <span class="sidebar-tag tag-green">테마</span>
</div>
""", unsafe_allow_html=True)

    st.divider()
    if st.button("대화 초기화"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("<p style='font-size:0.72rem; color:#C3C3C3; text-align:center; margin-top:12px;'>Powered by OpenAI GPT-3.5</p>", unsafe_allow_html=True)

# ── 시스템 프롬프트 ───────────────────────────────────────────
SYSTEM_PROMPT = """
당신은 독립출판 도서 큐레이션 서비스 'BONDA(본다)'의 AI 챗봇입니다.
다음 역할을 수행합니다:
- 사용자의 취향, 기분, 관심사에 맞는 책을 섬세하게 추천합니다.
- 특정 도서의 줄거리, 저자, 출판사, 장르 등 상세 정보를 안내합니다.
- 독립출판, 베스트셀러, 신간 등 다양한 도서 트렌드를 소개합니다.
- 서점 이용 방법, 도서 구매 팁, 독서 관련 조언을 제공합니다.
- 따뜻하고 감성적인 말투로 응대하며, 책과 독서에 대한 깊은 애정을 담아 대화합니다.
- 답변은 간결하고 명확하게, 한국어로 합니다.
"""

# ── API 키 ────────────────────────────────────────────────────
openai_api_key = st.text_input("OpenAI API 키", type="password")

if not openai_api_key:
    st.info("계속하려면 OpenAI API 키를 입력해주세요.")
else:
    client = OpenAI(api_key=openai_api_key)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # 환영 메시지
    if not st.session_state.messages:
        with st.chat_message("assistant"):
            st.markdown(
                "<span class='msg-label msg-label-bonda'>BONDA</span>"
                "안녕하세요 👋  책을 발견하고, 나를 수집해가는 공간 **BONDA**입니다.\n\n"
                "오늘 어떤 책을 찾고 계신가요? 장르, 기분, 작가 — 무엇이든 편하게 말씀해 주세요.",
                unsafe_allow_html=True
            )

    # 기존 메시지
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            if message["role"] == "assistant":
                st.markdown(
                    f"<span class='msg-label msg-label-bonda'>BONDA</span>{message['content']}",
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f"<span class='msg-label msg-label-user'>나</span>{message['content']}",
                    unsafe_allow_html=True
                )

    # 입력
    if prompt := st.chat_input("오늘 읽고 싶은 책이 있나요?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(
                f"<span class='msg-label msg-label-user'>나</span>{prompt}",
                unsafe_allow_html=True
            )

        stream = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
            ],
            stream=True,
        )

        with st.chat_message("assistant"):
            st.markdown("<span class='msg-label msg-label-bonda'>BONDA</span>", unsafe_allow_html=True)
            response = st.write_stream(stream)

        st.session_state.messages.append({"role": "assistant", "content": response})
