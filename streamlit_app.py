st.title("🎈 My new app")
"""
이 Streamlit 앱은 날짜별로 메모를 저장하고, 목록을 확인하며, 개별 메모를 삭제할 수 있는 메모장입니다.

주요 기능:
- 텍스트 입력을 통해 메모를 작성하고, 저장 시 날짜와 함께 저장됩니다.
- 저장된 메모 목록을 확인할 수 있습니다.
- 각 메모를 개별적으로 삭제할 수 있습니다.
"""

import streamlit as st
import os
import json
from datetime import datetime

st.title("📝 날짜별 메모장")

MEMO_FILE = "memos.json"

# 메모 불러오기
def load_memos():
    if os.path.exists(MEMO_FILE):
        with open(MEMO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# 메모 저장하기
def save_memos(memos):
    with open(MEMO_FILE, "w", encoding="utf-8") as f:
        json.dump(memos, f, ensure_ascii=False, indent=2)

# 메모 추가
def add_memo(text):
    memos = load_memos()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    memos.append({"date": now, "text": text})
    save_memos(memos)

# 메모 삭제
def delete_memo(idx):
    memos = load_memos()
    if 0 <= idx < len(memos):
        del memos[idx]
        save_memos(memos)

st.subheader("새 메모 작성")
memo_text = st.text_area("메모를 입력하세요", "", height=150)
if st.button("저장하기"):
    if memo_text.strip():
        add_memo(memo_text.strip())
        st.success("메모가 저장되었습니다!")
        st.experimental_rerun()
    else:
        st.warning("메모 내용을 입력하세요.")

st.subheader("저장된 메모 목록")
memos = load_memos()
if not memos:
    st.info("저장된 메모가 없습니다.")
else:
    for idx, memo in enumerate(reversed(memos)):
        col1, col2 = st.columns([8, 1])
        with col1:
            st.markdown(f"**{memo['date']}**\n{memo['text']}")
        with col2:
            if st.button("삭제", key=f"del_{len(memos)-1-idx}"):
                delete_memo(len(memos)-1-idx)
                st.success("메모가 삭제되었습니다.")
                st.experimental_rerun()
