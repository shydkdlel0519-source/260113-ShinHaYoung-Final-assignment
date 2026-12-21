import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="나만의 규칙 만들기", page_icon="✏️", layout="wide")
st.markdown("<style>@media print{[data-testid=stSidebar],header,footer,.no-print{display:none!important}"
            ".block-container{padding:0!important;max-width:none!important}}</style>", unsafe_allow_html=True)

st.title("✏️ 나만의 규칙 만들기")
if st.button("🏠 메인으로"):
    st.switch_page("streamlit_app.py")

kind = st.selectbox("어떤 규칙을 만들까요?", ["표 채우기", "규칙 찾기", "도형 선택하기", "시간표 채우기"])

if kind == "표 채우기":
    size = st.radio("표 크기", [3, 4, 5], horizontal=True)
    op = st.radio("규칙", ["덧셈", "뺄셈"], horizontal=True)
    step = st.number_input("한 칸의 변화량", 1, 10, 1)
    grid = []
    for r in range(size):
        row = []
        for c in range(size):
            value = c * step if op == "덧셈" else max(0, (size - 1 - c) * step)
            row.append(value)
        grid.append(row)
    st.subheader("미리보기")
    for r in range(size):
        cols = st.columns(size)
        for c, col in enumerate(cols):
            col.markdown(f"<div style='border:2px solid #64748b;border-radius:8px;text-align:center;font-size:1.5rem;padding:10px'>{grid[r][c]}</div>", unsafe_allow_html=True)
    st.session_state.custom_output = "<h2>표 채우기</h2>" + "<br>".join(" | ".join(map(str, row)) for row in grid)

elif kind == "규칙 찾기":
    options = ["🍎", "🍌", "🚗", "⭐", "❤️", "🐶", "🌸"]
    if "custom_pattern" not in st.session_state:
        st.session_state.custom_pattern = []
    st.caption("그림을 클릭하면 왼쪽부터 차례로 배열됩니다.")
    cols = st.columns(len(options))
    for col, symbol in zip(cols, options):
        if col.button(symbol):
            st.session_state.custom_pattern.append(symbol)
            st.rerun()
    c1, c2 = st.columns(2)
    if c1.button("마지막 그림 삭제") and st.session_state.custom_pattern:
        st.session_state.custom_pattern.pop()
        st.rerun()
    if c2.button("처음부터 다시"):
        st.session_state.custom_pattern = []
        st.rerun()
    st.markdown(f"<div style='font-size:3rem;text-align:center'>{' '.join(st.session_state.custom_pattern)}</div>", unsafe_allow_html=True)
    st.session_state.custom_output = "<h2>규칙 찾기</h2>" + " ".join(st.session_state.custom_pattern) + "  ❓"

elif kind == "도형 선택하기":
    st.caption("각 면의 분할과 색칠 상태를 직접 설정한 뒤 Canvas 미리보기로 확인합니다.")
    shape = st.radio("기본 도형", ["사각형", "삼각형"], horizontal=True)
    divisions = st.radio("면 분할", [2, 3, 4], horizontal=True)
    face = st.selectbox("색칠할 면", list(range(1, divisions + 1)))
    color = st.color_picker("색상", "#ef4444")
    st.subheader("도형 Canvas 미리보기")
    faces = []
    for i in range(divisions):
        faces.append(color if i + 1 == face else "#ffffff")
    if shape == "사각형" and divisions == 4:
        canvas = (
            f"<canvas id='c' width='300' height='300'></canvas><script>"
            f"const c=document.getElementById('c').getContext('2d');"
            f"c.strokeStyle='#334155';c.lineWidth=4;"
            f"const colors={faces};"
            f"for(let i=0;i<2;i++)for(let j=0;j<2;j++){{c.fillStyle=colors[i*2+j];"
            f"c.fillRect(j*150,i*150,150,150);c.strokeRect(j*150,i*150,150,150)}}"
            f"</script>"
        )
    else:
        canvas = (
            f"<canvas id='c' width='300' height='300'></canvas><script>"
            f"const c=document.getElementById('c').getContext('2d');c.strokeStyle='#334155';c.lineWidth=4;"
            f"c.fillStyle='{faces[face-1]}';c.beginPath();c.moveTo(150,10);c.lineTo(290,280);"
            f"c.lineTo(10,280);c.closePath();c.fill();c.stroke();</script>"
        )
    components.html(canvas, height=320)
    st.session_state.custom_output = f"<h2>도형 선택하기</h2><p>{shape}, 분할 {divisions}, {face}번 면 색칠</p>"

else:
    vehicle = st.radio("이동수단", ["버스", "배", "비행기"], horizontal=True)
    destination = st.text_input("행선지", "서울")
    count = st.slider("시간표 항목 수", 3, 8, 5)
    start = st.text_input("첫 출발 시각", "09:00")
    interval = st.number_input("출발 간격(분)", 10, 120, 60)
    st.subheader("미리보기")
    hour, minute = map(int, start.split(":"))
    times = []
    total = hour * 60 + minute
    for i in range(count):
        minute_total = total + i * interval
        times.append(f"{minute_total//60:02d}:{minute_total%60:02d}")
    st.write("  |  ".join(times))
    st.session_state.custom_output = f"<h2>{vehicle} 시간표 ({destination})</h2>" + " | ".join(times)

st.divider()
st.subheader("출력 미리보기")
st.markdown(st.session_state.get("custom_output", ""), unsafe_allow_html=True)
st.markdown("문제를 풀 빈칸: ____________________", unsafe_allow_html=True)
if st.button("출력하기", type="primary"):
    components.html("<script>window.print()</script>", height=0)