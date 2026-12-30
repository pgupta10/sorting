from pathlib import Path
import streamlit as st

st.set_page_config(page_title="House Sorting", layout="wide")
st.html("<style>.block-container{padding:2.5rem 1rem 0;max-width:100%}</style>")
page = (Path(__file__).parent / "game.html").read_text(encoding="utf-8")
st.iframe(page, height=900)
