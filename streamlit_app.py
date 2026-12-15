"""小猪回圈。在独立的文档中运行游戏，进度由玩家的浏览器保存。"""
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="小猪回圈",
    page_icon="🐷",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 横屏和地址栏变化时，游戏的实际视口始终与屏幕可用区域一致。
st.html("""
<style>
  html, body, .stApp { background: #ffedee; overflow: hidden; overscroll-behavior: none; }
  [data-testid="stHeader"] { display: none; }
  [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
  iframe[title="小猪回圈"] {
    display: block; position: fixed; inset: 0; width: 100% !important;
    height: 100vh !important; height: 100dvh !important;
    max-width: none; max-height: none; padding: 0; margin: 0;
    border: 0; z-index: 2; background: #ffedee;
  }
</style>
""")
st.iframe(Path(__file__).with_name("index.html"), height="stretch", alt="小猪回圈")
