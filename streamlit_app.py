import streamlit as st

st.set_page_config(page_title="규칙 탐험대!", page_icon="🧭", layout="wide")

st.markdown("""
<style>
.block-container {max-width: 1100px; padding-top: 2rem;}
h1, h2, h3, p, label, button {font-family: 'Noto Sans KR', sans-serif;}
.hero {text-align:center; background:#eef7ff; border-radius:24px; padding:28px 18px; margin-bottom:20px;}
.hero h1 {font-size:3rem; margin:0;}
.activity {background:white; border:3px solid #d8e8ff; border-radius:22px; padding:18px;
           text-align:center; min-height:210px;}
.activity-icon {font-size:4.5rem;}
.activity-name {font-size:1.45rem; font-weight:800; margin:8px 0;}
.activity-desc {color:#465; min-height:48px;}
div.stButton > button {width:100%; min-height:58px; border-radius:16px; font-size:1.15rem; font-weight:800;}
.stTabs [data-baseweb="tab-list"] {gap:8px;}
@media print {
  [data-testid="stSidebar"], header, footer, .stButton {display:none !important;}
  .block-container {padding:0; max-width:none;}
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🧭 규칙 탐험대!</h1>
  <p style="font-size:1.25rem">숨겨진 규칙을 찾아 나만의 규칙도 만들어 보자!</p>
</div>
""", unsafe_allow_html=True)

activities = [
    ("📊", "표 채우기", "숫자 사이의 규칙을 찾아 빈칸을 채워요!", "pages/1_표_채우기.py"),
    ("🍎", "규칙 찾기", "반복되는 그림의 순서를 찾아요!", "pages/2_규칙_찾기.py"),
    ("🔷", "도형 선택하기", "색칠된 도형의 다음 모양을 찾아요!", "pages/3_도형_선택하기.py"),
    ("🚌", "시간표 채우기", "버스와 배의 출발 시각을 찾아요!", "pages/4_시각표_완성하기.py"),
    ("✏️", "나만의 규칙 만들기", "내가 만든 규칙을 친구와 나눠요!", "pages/5_나만의_규칙_만들기.py"),
]

for row in range(0, 5, 3):
    cols = st.columns(3)
    for col, (icon, name, desc, page) in zip(cols, activities[row:row + 3]):
        with col:
            st.markdown(f'<div class="activity"><div class="activity-icon">{icon}</div>'
                        f'<div class="activity-name">{name}</div><div class="activity-desc">{desc}</div></div>',
                        unsafe_allow_html=True)
            if st.button(f"{name} 시작", key=f"start_{row}_{name}"):
                st.switch_page(page)
