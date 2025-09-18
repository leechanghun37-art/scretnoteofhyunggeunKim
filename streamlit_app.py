st.title("🎈 My new app")
"""
이 Streamlit 앱은 간단한 메모장 기능을 제공합니다.

주요 기능:
- 텍스트 입력을 통해 메모를 작성할 수 있습니다.
- 저장 버튼을 누르면 메모가 파일로 저장됩니다.
- 저장된 메모를 불러와서 확인할 수 있습니다.
"""

import streamlit as st
import os

st.title("📝 간단한 메모장")

MEMO_FILE = "memo.txt"

# 저장된 메모 불러오기
def load_memo():
    if os.path.exists(MEMO_FILE):
        with open(MEMO_FILE, "r", encoding="utf-8") as f:
            return f.read()
    return ""

# 메모 저장하기
def save_memo(text):
    with open(MEMO_FILE, "w", encoding="utf-8") as f:
        f.write(text)

st.subheader("메모를 입력하세요:")
memo_text = st.text_area("", value=load_memo(), height=200)

if st.button("저장하기"):
    save_memo(memo_text)
    st.success("메모가 저장되었습니다!")

st.subheader("저장된 메모:")
st.write(load_memo())
