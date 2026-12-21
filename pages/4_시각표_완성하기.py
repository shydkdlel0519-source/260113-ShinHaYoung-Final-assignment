import random
import streamlit as st

st.set_page_config(page_title="시간표 채우기", page_icon="🚌", layout="wide")

if "time_streak" not in st.session_state:
    st.session_state.time_streak = 0
if "time_problem" not in st.session_state:
    st.session_state.time_problem = None

def fmt(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"

def make_time_problem(streak):
    interval = 60 if streak < 2 else 30 if streak < 5 else 10
    start = random.choice([540, 600, 660, 720])
    times = [start + i * interval for i in range(5)]
    blank = random.randrange(1, 5)
    choices = {fmt(times[blank]), fmt(times[blank] - interval), fmt(times[blank] + interval),
               fmt(min(1439, times[blank] + 5))}
    return times, blank, interval, sorted(choices)

if st.session_state.time_problem is None:
    st.session_state.time_problem = make_time_problem(st.session_state.time_streak)

st.title("🚌 시간표 채우기")
st.caption(f"연속 정답: {st.session_state.time_streak}개")
if st.button("🏠 메인으로"):
    st.switch_page("streamlit_app.py")

transport = random.choice(["🚌 서울행 버스 시간표", "⛴ 섬마을행 배 시간표", "✈️ 제주행 비행기 시간표"])
st.subheader(transport)
times, blank, interval, choices = st.session_state.time_problem
st.caption(f"출발 간격 힌트는 다음 칸을 확인해 보세요.")

cols = st.columns(5)
for i, (col, minute) in enumerate(zip(cols, times)):
    with col:
        st.markdown(f"<div style='border:2px solid #94a3b8;border-radius:12px;text-align:center;"
                    f"font-size:1.8rem;font-weight:800;padding:16px;margin-bottom:8px'>"
                    f"{'❓' if i == blank else fmt(minute)}</div>", unsafe_allow_html=True)

choice = st.radio("빈칸의 시각을 골라요", choices, horizontal=True)
if st.button("정답 확인", type="primary"):
    if choice == fmt(times[blank]):
        st.success("✅ 정답! 시간표를 잘 완성했어요.")
        st.session_state.time_streak += 1
        st.session_state.time_solved = True
    else:
        st.error("❌ 다시 한 번 비교해 볼까요?")
        st.info("힌트: 앞의 출발과 다음 출발은 몇 분 차이일까?")

if st.session_state.get("time_solved"):
    if st.button("다음 문제"):
        st.session_state.time_problem = make_time_problem(st.session_state.time_streak)
        st.session_state.time_solved = False
        st.rerun()