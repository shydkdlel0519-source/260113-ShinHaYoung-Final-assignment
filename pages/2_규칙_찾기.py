import random
import streamlit as st

st.set_page_config(page_title="규칙 찾기", page_icon="🍎", layout="wide")

if "pattern_streak" not in st.session_state:
    st.session_state.pattern_streak = 0
if "pattern_problem" not in st.session_state:
    st.session_state.pattern_problem = None

symbols = ["🍎", "🍌", "🚗", "⭐", "❤️", "🐶", "🌸"]

def make_pattern(streak):
    count = 2 if streak < 3 else 3 if streak < 6 else 4
    period = random.sample(symbols, count)
    repeats = 3 if streak < 5 else 4
    sequence = (period * repeats)[:count * repeats]
    blank = random.randint(max(2, count), len(sequence)-1)
    answer = sequence[blank]
    choices = random.sample([x for x in symbols if x != answer], 3) + [answer]
    random.shuffle(choices)
    return sequence, blank, answer, choices, count, period

if st.session_state.pattern_problem is None:
    st.session_state.pattern_problem = make_pattern(st.session_state.pattern_streak)

st.title("🍎 그림 규칙 찾기")
st.caption(f"연속 정답: {st.session_state.pattern_streak}개")
if st.button("🏠 메인으로"):
    st.switch_page("streamlit_app.py")

sequence, blank, answer, choices, count, period = st.session_state.pattern_problem
st.subheader("빈칸에 들어갈 그림은 무엇일까요?")
display = "".join("❓" if i == blank else symbol for i, symbol in enumerate(sequence))
st.markdown(f"<div style='font-size:3.2rem;text-align:center;padding:20px'>{display}</div>", unsafe_allow_html=True)

choice = st.radio("아래 그림 중 하나를 골라요", choices, horizontal=True)
if st.button("정답 확인", type="primary"):
    if choice == answer:
        st.success("✅ 정답! 그림들이 같은 순서로 반복됐어요.")
        st.session_state.pattern_streak += 1
        st.session_state.pattern_solved = True
    else:
        st.error("❌ 조금 더 살펴볼까요?")
        st.info("힌트: 처음에 나온 그림들이 어떤 순서로 반복되는지 살펴보자!")

if st.session_state.get("pattern_solved"):
    st.markdown(f"규칙 설명: {' → '.join(period)} 순서로 반복됩니다.")
    if st.button("다음 문제"):
        st.session_state.pattern_problem = make_pattern(st.session_state.pattern_streak)
        st.session_state.pattern_solved = False
        st.rerun()