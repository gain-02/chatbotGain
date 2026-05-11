import streamlit as st
from openai import OpenAI

# ── 페이지 기본 설정 ──────────────────────────────────────────
st.set_page_config(
    page_title="북이 BookI",
    page_icon="📚",
    layout="centered",
)

# ── 컬러 시스템 & 커스텀 CSS ──────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@300;400;500;600&family=Noto+Sans+KR:wght@300;400;500&display=swap');

/* ── CSS Variables (디자인 컨셉 컬러) ── */
:root {
    --default-primary:   #F5F4F3;
    --default-secondary: #FCFCFB;
    --default-tertiary:  #FDFDFD;
    --default-inverse:   #ffffff;
    --default-base:      #C3C3C3;

    --accent-primary:    #524545;
    --accent-secondary:  #392E2E;
    --accent-tertiary:   #695B5B;

    --context-writer:    #FDF9F9;
    --context-theme:     #F9FCFE;
    --context-store:     #F8FCF9;

    --graph-primary:     #DD9797;
    --graph-secondary:   #90B7D5;
    --graph-tertiary:    #85C88E;
}

/* ── 전체 앱 배경 ── */
.stApp {
    background-color: var(--default-primary);
    font-family: 'Noto Sans KR', sans-serif;
}

/* ── 메인 컨테이너 ── */
.main .block-container {
    background-color: var(--default-secondary);
    border-radius: 16px;
    padding: 2.5rem 2.5rem 2rem;
    max-width: 780px;
    box-shadow: 0 2px 24px rgba(82, 69, 69, 0.07);
    border: 1px solid rgba(195, 195, 195, 0.4);
}

/* ── 타이틀 ── */
h1 {
    font-family: 'Noto Serif KR', serif !important;
    color: var(--accent-secondary) !important;
    font-size: 1.9rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.5px;
    border-bottom: 2px solid var(--graph-primary);
    padding-bottom: 0.6rem;
    margin-bottom: 0.4rem !important;
}

/* ── 서브 텍스트 ── */
p, .stMarkdown p {
    color: var(--accent-tertiary);
    font-size: 0.88rem;
    line-height: 1.7;
}

/* ── 사이드바 ── */
[data-testid="stSidebar"] {
    background-color: var(--context-writer) !important;
    border-right: 1px solid rgba(195, 195, 195, 0.5);
}
[data-testid="stSidebar"] h2 {
    font-family: 'Noto Serif KR', serif !important;
    color: var(--accent-secondary) !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: var(--accent-tertiary) !important;
    font-size: 0.85rem;
}
[data-testid="stSidebar"] hr {
    border-color: var(--default-base);
}

/* ── 버튼 (대화 초기화) ── */
.stButton button {
    background-color: var(--accent-primary) !important;
    color: var(--default-inverse) !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-size: 0.83rem !important;
    font-weight: 500 !important;
    padding: 0.45rem 1rem !important;
    transition: background-color 0.2s ease;
    width: 100%;
}
.stButton button:hover {
    background-color: var(--accent-secondary) !important;
}

/* ── API 키 입력창 ── */
.stTextInput label {
    color: var(--accent-primary) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}
.stTextInput input {
    background-color: var(--default-tertiary) !important;
    border: 1px solid var(--default-base) !important;
    border-radius: 8px !important;
    color: var(--accent-secondary) !important;
    font-size: 0.88rem !important;
}
.stTextInput input:focus {
    border-color: var(--accent-primary) !important;
    box-shadow: 0 0 0 2px rgba(82, 69, 69, 0.12) !important;
}

/* ── 채팅 입력창 ── */
.stChatInput textarea {
    background-color: var(--default-tertiary) !important;
    border: 1.5px solid var(--default-base) !important;
    border-radius: 12px !important;
    color: var(--accent-secondary) !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    font-size: 0.88rem !important;
}
.stChatInput textarea:focus {
    border-color: var(--accent-primary) !important;
    box-shadow: 0 0 0 2px rgba(82, 69, 69, 0.1) !important;
}

/* ── 채팅 버블 - 사용자 ── */
[data-testid="stChatMessageContent"] {
    font-size: 0.9rem !important;
    line-height: 1.75 !important;
    color: var(--accent-secondary) !important;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background-color: var(--context-writer) !important;
    border-radius: 12px;
    padding: 0.8rem 1rem !important;
    border: 1px solid rgba(195,195,195,0.35);
    margin-bottom: 0.5rem;
}

/* ── 채팅 버블 - 어시스턴트 ── */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    background-color: var(--default-inverse) !important;
    border-radius: 12px;
    padding: 0.8rem 1rem !important;
    border: 1px solid rgba(195,195,195,0.35);
    margin-bottom: 0.5rem;
}

/* ── info 박스 ── */
.stAlert {
    background-color: var(--context-theme) !important;
    border: 1px solid rgba(144, 183, 213, 0.4) !important;
    border-radius: 10px !important;
    color: var(--accent-primary) !important;
    font-size: 0.86rem !important;
}

/* ── divider ── */
hr {
    border-color: var(--default-base) !important;
    opacity: 0.4;
}

/* ── 스크롤바 ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--default-primary); }
::-webkit-scrollbar-thumb {
    background: var(--default-base);
    border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover { background: var(--accent-tertiary); }
</style>
""", unsafe_allow_html=True)


# ── 타이틀 & 소개 ──────────────────────────────────────────────
st.title("📚 북이 BookI")
st.write("도서 및 서점 전문 AI 챗봇입니다. 책 추천부터 서점 안내까지 편하게 물어보세요.")

# ── 사이드바 ───────────────────────────────────────────────────
with st.sidebar:
    st.header("📖 북이와 나눌 수 있는 이야기")
    st.markdown("""
- 📕 &nbsp;**책 추천** — 장르, 기분, 나이별
- 🔍 &nbsp;**도서 정보** — 줄거리, 작가, 출판사
- 🏪 &nbsp;**서점 안내** — 이용 방법, 구매 팁
- ✍️ &nbsp;**작가 & 출판사** 정보
- 📅 &nbsp;**신간 & 베스트셀러** 트렌드
    """)
    st.divider()
    if st.button("🗑️ 대화 초기화"):
        st.session_state.messages = []
        st.rerun()
    st.divider()
    st.markdown("<p style='font-size:0.75rem; color:#C3C3C3; text-align:center;'>Powered by OpenAI GPT-3.5</p>", unsafe_allow_html=True)

# ── 시스템 프롬프트 ────────────────────────────────────────────
SYSTEM_PROMPT = """
당신은 도서 및 서점 전문 AI 챗봇 '북이(BookI)'입니다.
다음 역할을 수행합니다:
- 사용자의 취향과 관심사에 맞는 책을 추천해줍니다.
- 특정 도서의 줄거리, 저자, 출판사, 장르 등 상세 정보를 안내합니다.
- 베스트셀러, 신간, 스테디셀러 등 다양한 도서 트렌드를 소개합니다.
- 서점 이용 방법, 도서 구매 팁, 독서 관련 조언을 제공합니다.
- 항상 친절하고 따뜻한 말투로 응대하며, 독서에 대한 열정을 나눕니다.
- 답변은 한국어로 합니다.
"""

# ── API 키 입력 ────────────────────────────────────────────────
openai_api_key = st.text_input("OpenAI API 키", type="password")
if not openai_api_key:
    st.info("계속하려면 OpenAI API 키를 입력해주세요. 🗝️")
else:
    client = OpenAI(api_key=openai_api_key)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # 환영 메시지
    if not st.session_state.messages:
        with st.chat_message("assistant"):
            st.markdown("안녕하세요! 📚 저는 도서 전문 챗봇 **북이(BookI)**입니다.\n\n읽고 싶은 책, 찾고 싶은 책, 고민되는 책 — 무엇이든 편하게 말씀해 주세요!")

    # 기존 메시지 출력
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 채팅 입력
    if prompt := st.chat_input("예) 오늘 기분에 맞는 소설 추천해줘 📖"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        stream = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
            ],
            stream=True,
        )

        with st.chat_message("assistant"):
            response = st.write_stream(stream)
        st.session_state.messages.append({"role": "assistant", "content": response})
