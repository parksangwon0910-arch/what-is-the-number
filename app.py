import streamlit as st
import random

# --- 기본 설정 ---
st.set_page_config(page_title="숫자 맞추기 게임", page_icon="🎯")

# --- 제목 ---
st.title("🎯 숫자 맞추기 게임")
st.write("1부터 100 사이의 숫자를 맞춰봐!")

# --- 세션 상태 초기화 ---
if "answer" not in st.session_state:
    st.session_state.answer = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "게임 시작!"

# --- 입력 ---
guess = st.number_input("숫자를 입력하세요:", min_value=1, max_value=100, step=1)
submit = st.button("확인")

# --- 로직 ---
if submit:
    st.session_state.attempts += 1
    if guess < st.session_state.answer:
        st.session_state.message = "더 높아요 ⬆️"
    elif guess > st.session_state.answer:
        st.session_state.message = "더 낮아요 ⬇️"
    else:
        st.session_state.message = f"정답! 🎉 {st.session_state.attempts}번 만에 맞췄어요!"
        st.session_state.answer = random.randint(1, 100)
        st.session_state.attempts = 0

st.write(st.session_state.message)

# --- 새 게임 버튼 ---
if st.button("새 게임 시작"):
    st.session_state.answer = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.message = "게임을 다시 시작했어요!"
    st.rerun()
