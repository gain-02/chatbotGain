import streamlit as st
from openai import OpenAI

# 제목과 설명 표시
st.title("📚 북스토어 챗봇")
st.write(
    "안녕하세요! 도서 및 서점 전문 챗봇입니다. "
    "책 추천, 도서 정보, 서점 관련 질문 등 무엇이든 물어보세요! "
    "사용하려면 OpenAI API 키가 필요하며, [여기](https://platform.openai.com/account/api-keys)에서 발급받을 수 있습니다."
)

# 사이드바 구성
with st.sidebar:
    st.header("📖 북스토어 챗봇 안내")
    st.markdown(
        """
        이런 것들을 도와드릴 수 있어요!
        - 📕 책 추천 (장르, 나이, 취향별)
        - 🔍 도서 정보 검색
        - 🏪 서점 이용 안내
        - ✍️ 작가 및 출판사 정보
        - 📅 신간 도서 안내
        """
    )
    st.divider()
    if st.button("🗑️ 대화 초기화"):
        st.session_state.messages = []
        st.rerun()

# 시스템 프롬프트 정의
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

# OpenAI API 키 입력
openai_api_key = st.text_input("OpenAI API 키", type="password")
if not openai_api_key:
    st.info("계속하려면 OpenAI API 키를 입력해주세요.", icon="🗝️")
else:
    # OpenAI 클라이언트 생성
    client = OpenAI(api_key=openai_api_key)

    # 세션 상태 초기화
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # 초기 환영 메시지
    if not st.session_state.messages:
        with st.chat_message("assistant"):
            st.markdown("안녕하세요! 📚 저는 도서 전문 챗봇 **북이(BookI)**입니다. 책 추천, 도서 정보, 서점 관련 질문 등 무엇이든 물어보세요!")

    # 기존 채팅 메시지 표시
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 채팅 입력
    if prompt := st.chat_input("책에 대해 무엇이든 물어보세요! 예) 오늘 읽을 소설 추천해줘"):
        # 사용자 메시지 저장 및 표시
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # OpenAI API 호출 (시스템 프롬프트 포함)
        stream = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
            ],
            stream=True,
        )

        # 응답 스트리밍 및 저장
        with st.chat_message("assistant"):
            response = st.write_stream(stream)
        st.session_state.messages.append({"role": "assistant", "content": response})
