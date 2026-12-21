import random
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="도형 선택하기", page_icon="🔷", layout="wide")

if "shape_streak" not in st.session_state:
    st.session_state.shape_streak = 0
if "shape_problem" not in st.session_state:
    st.session_state.shape_problem = None

def square_svg(active, size=150):
    colors = ["#ffffff", "#ffffff", "#ffffff", "#ffffff"]
    colors[active % 4] = "#ef4444"
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">'
            f'<rect x="2" y="2" width="46" height="46" fill="{colors[0]}" stroke="#334155" stroke-width="3"/>'
            f'<rect x="52" y="2" width="46" height="46" fill="{colors[1]}" stroke="#334155" stroke-width="3"/>'
            f'<rect x="52" y="52" width="46" height="46" fill="{colors[2]}" stroke="#334155" stroke-width="3"/>'
            f'<rect x="2" y="52" width="46" height="46" fill="{colors[3]}" stroke="#334155" stroke-width="3"/></svg>')

def make_shape_problem(streak):
    shown = 4
    blank = random.randrange(shown)
    start = random.randrange(4)
    active = [(start + i) % 4 for i in range(shown)]
    answer = active[blank]
    distractors = [x for x in range(4) if x != answer]
    choices = [answer] + random.sample(distractors, 3)
    random.shuffle(choices)
    return active, blank, answer, choices

if st.session_state.shape_problem is None:
    st.session_state.shape_problem = make_shape_problem(st.session_state.shape_streak)

st.title("🔷 도형 선택하기")
st.caption(f"연속 정답: {st.session_state.shape_streak}개")
if st.button("🏠 메인으로"):
    st.switch_page("streamlit_app.py")

active, blank, answer, choices = st.session_state.shape_problem
st.subheader("색칠한 면이 시계 방향으로 한 칸씩 움직여요")
sequence_html = "".join(
    '<div style="display:inline-block;margin:8px;padding:8px;border:3px solid #94a3b8;border-radius:12px">'
    + ("<div style='width:150px;height:150px;display:grid;place-items:center;font-size:4rem'>❓</div>"
       if i == blank else square_svg(x))
    + "</div>" for i, x in enumerate(active)
)
components.html(f"<div style='text-align:center'>{sequence_html}</div>", height=210)

choice_labels = [f"선택 {i+1}" for i in range(4)]
choice = st.radio("빈칸에 들어갈 도형을 골라요", choice_labels, horizontal=True)
selected = choices[choice_labels.index(choice)]

cols = st.columns(4)
for i, (c, value) in enumerate(zip(cols, choices)):
    with c:
        components.html(f"<div style='text-align:center'>{square_svg(value)}</div>", height=170)
        if selected == value:
            c.caption("✅ 선택됨")

if st.button("정답 확인", type="primary"):
    if selected == answer:
        st.success("✅ 정답! 색칠된 면이 시계 방향으로 움직였어요.")
        st.session_state.shape_streak += 1
        st.session_state.shape_solved = True
    else:
        st.error("❌ 조금만 다시 살펴볼까요?")
        st.info("힌트: 색칠된 부분이 시계 방향으로 어떻게 움직이는지 살펴보자!")

if st.session_state.get("shape_solved"):
    if st.button("다음 문제"):
        st.session_state.shape_problem = make_shape_problem(st.session_state.shape_streak)
        st.session_state.shape_solved = False
        st.rerun()