import random
import streamlit as st

st.set_page_config(page_title="표 채우기", page_icon="📊", layout="wide")
st.markdown("<style>.block-container{max-width:1100px}.cell{font-size:1.8rem;font-weight:800;text-align:center;padding:12px}"
            "div.stButton>button{font-size:1.15rem;min-height:58px}</style>", unsafe_allow_html=True)

if "table_streak" not in st.session_state:
    st.session_state.table_streak = 0
if "table_problem" not in st.session_state:
    st.session_state.table_problem = None

def make_problem(streak):
    if streak < 2:
        size, step, op = 3, 1, "add"
    elif streak < 4:
        size, step, op = 3, 2, "add"
    elif streak < 6:
        size, step, op = 3, 3, random.choice(["add", "sub"])
    elif streak < 8:
        size, step, op = 4, random.randint(1, 3), random.choice(["add", "sub"])
    else:
        size, step, op = 5, random.randint(1, 4), random.choice(["add", "sub"])
    start = random.randint(1, 12)
    horizontal = random.choice([True, False])
    grid = [[0] * size for _ in range(size)]
    for r in range(size):
        for c in range(size):
            base = c if horizontal else r
            grid[r][c] = start + base * step if op == "add" else start + (size - 1 - base) * step
    positions = [(r, c) for r in range(size) for c in range(size)]
    blanks = random.sample(positions, k=min(2, size))
    return {"size": size, "grid": grid, "blanks": blanks}

if st.session_state.table_problem is None:
    st.session_state.table_problem = make_problem(st.session_state.table_streak)

st.title("📊 표 채우기")
st.caption(f"연속 정답: {st.session_state.table_streak}개")
if st.button("🏠 메인으로"):
    st.switch_page("streamlit_app.py")

problem = st.session_state.table_problem
size = problem["size"]
answer_key = f"table_answers_{id(problem)}"
answers = st.session_state.setdefault(answer_key, {})

st.subheader("빈칸에 알맞은 수를 넣어 보세요")
for r in range(size):
    cols = st.columns(size)
    for c, col in enumerate(cols):
        with col:
            if (r, c) in problem["blanks"]:
                answers[(r, c)] = col.number_input(
                    f"{r+1}행 {c+1}칸", min_value=0, max_value=999,
                    key=f"{answer_key}_{r}_{c}", label_visibility="collapsed")
            else:
                col.markdown(f'<div class="cell">{problem["grid"][r][c]}</div>', unsafe_allow_html=True)

if st.button("정답 확인", type="primary"):
    correct = all(answers.get(pos) == problem["grid"][pos[0]][pos[1]] for pos in problem["blanks"])
    if correct:
        st.success("✅ 정답이에요! 아주 잘 찾았어요!")
        st.session_state.table_streak += 1
        st.session_state["table_solved"] = True
    else:
        st.error("❌ 다시 생각해 보아요.")
        st.info("힌트: 가로 또는 세로로 숫자가 얼마나 늘거나 줄어드는지 살펴볼까요?")

if st.session_state.get("table_solved"):
    if st.button("다음 문제"):
        st.session_state.table_problem = make_problem(st.session_state.table_streak)
        st.session_state["table_solved"] = False
        st.rerun()