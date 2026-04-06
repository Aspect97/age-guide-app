import streamlit as st
import time

# Basic Setup
st.set_page_config(page_title="Age Guide AI", layout="centered")

# Simple Styling that won't cause errors
st.markdown("""
    <style>
    .stApp { background-color: #121212; color: #ffffff; }
    div.stButton > button:first-child {
        width: 100%;
        height: 100px;
        font-size: 24px;
        border-radius: 20px;
        background-color: #1E88E5;
        color: white;
        font-weight: bold;
    }
    .result-banner {
        background-color: #2E7D32;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 28px;
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("👤 Age Guide AI")

# Create a space for the result banner
result_area = st.empty()

st.write("---")
st.info("👋 Assistant: I'm ready! Tap the big button below and say 'Scan'.")

# Push the button to the bottom using empty space
for _ in range(5):
    st.write("")

if st.button("🎤 HOLD TO SCAN"):
    st.warning("Assistant: Great! Remember to clear your neck and hold still.")
    
    # Countdown
    count_space = st.empty()
    for i in [3, 2, 1]:
        count_space.header(f"✨ {i}...")
        time.sleep(1)
    
    count_space.header("📸 SCANNING!")
    time.sleep(1)
    count_space.empty()
    
    # Show the Big Banner
    result_area.markdown('<div class="result-banner">✅ Estimated Age: 16–17</div>', unsafe_allow_html=True)
    st.balloons()
