import streamlit as st
import time

# Custom Styling for Accessibility
st.set_page_config(page_title="Age Guide AI", layout="centered")
st.markdown("""
    <style>
    .main { background-color: #121212; color: #ffffff; }
    .stButton>button { 
        width: 100%; height: 100px; font-size: 28px; 
        border-radius: 25px; background-color: #1E88E5; color: white;
    }
    .result-banner {
        background-color: #43A047; padding: 20px; 
        border-radius: 15px; text-align: center; font-size: 30px;
    }
    </style>
    """, unsafe_allow_stdio=True)

st.title("👤 Age Guide AI")

# Result Area (The Big Banner)
result_placeholder = st.empty()

st.write("---")
st.info("👋 Hello! I'm your assistant. Tap below and say 'Scan' when you're ready.")

# The Bottom-Heavy Button
if st.button("🎤 HOLD TO SCAN"):
    # Pre-check Tip
    st.warning("Assistant: Great! Just remember to clear your neck area and hold still.")
    
    # Countdown Logic
    timer_text = st.empty()
    for i in range(3, 0, -1):
        timer_text.header(f"✨ {i}...")
        time.sleep(1)
    
    timer_text.header("📸 SCANNING!")
    time.sleep(1)
    
    # Final Result Banner
    timer_text.empty()
    result_placeholder.markdown('<div class="result-banner">✅ Estimated Age: 16–17</div>', unsafe_allow_stdio=True)
    st.balloons()
