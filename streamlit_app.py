"""
이 Streamlit 앱은 간단한 웹 애플리케이션 예시입니다.

주요 기능:
- 상단에 "🎈 My new app" 제목을 표시합니다.
- 안내 문구와 Streamlit 공식 문서 링크를 제공합니다.

추가 기능 구현을 위한 템플릿으로 사용할 수 있습니다.
"""
import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
