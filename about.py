import streamlit as st
import base64

st.set_page_config(page_title="Flight Delay Prediction", layout="centered")

# Load background image
with open("aboutbg.jpg", "rb") as img_file:
    bg_data = base64.b64encode(img_file.read()).decode()

# CSS Styling
st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{bg_data}");
        background-size: cover;
        background-attachment: fixed;
    }}
    .main-box {{
        max-width: 900px;
        margin: 2rem auto;
        padding: 2.5rem;
        background-color: rgba(0, 0, 0, 0.6);
        border-radius: 100px;
        box-shadow: 0 0 30px #00ccff;
        animation: glowBox 3s infinite alternate;
    }}
    @keyframes glowBox {{
        0% {{ box-shadow: 0 0 10px #00ccff; }}
        100% {{ box-shadow: 0 0 25px #00ccff; }}
    }}
    .main-title {{
        font-size: 40px;
        font-weight: bold;
        color: #00aaff;
        text-align: center;
        text-shadow: 0 0 15px #00aaff;
        font-family: 'Segoe UI', sans-serif;
        animation: glowText 2s ease-in-out infinite alternate;
    }}
    @keyframes glowText {{
        from {{ text-shadow: 0 0 15px #00aaff; }}
        to {{ text-shadow: 0 0 25px #00aaff; }}
    }}
    .sub-title {{
        font-size: 18px;
        font-weight: bold;
        color: #f8f8f8;
        text-align: center;
        margin-bottom: 1.5rem;
    }}
    .description {{
        font-size: 16px;
        color: white;
        text-align: center;
        margin-bottom: 1.5rem;
    }}
    .creator-info {{
        font-size: 18px;
        font-weight: bold;
        text-align: center;
        color: #ffd700;
        margin-bottom: 2rem;
    }}
    .center-btn {{
        display: flex;
        justify-content: center;
        margin: 2rem 0;
    }}
    .side-buttons {{
        display: flex;
        justify-content: space-between;
        padding: 0 2rem;
    }}
    .glow-btn {{
        padding: 0.75rem 2rem;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        background-color: #000000cc;
        color: white;
        border: none;
        animation: pulseBtn 1.5s infinite;
        cursor: pointer;
    }}
    @keyframes pulseBtn {{
        0% {{ box-shadow: 0 0 5px #00ccff; }}
        100% {{ box-shadow: 0 0 15px #00ccff; }}
    }}
    a {{
        text-decoration: none;
    }}
    </style>
""", unsafe_allow_html=True)

# HTML Content
st.markdown("""
    <div class='main-box'>
        <div class='main-title'>✈️ Flight Delay Prediction</div>
        <div class='sub-title'>AI-powered prediction using LSTM + Time Features</div>
        <div class='description'>
            This project predicts flight delays using deep learning models based on LSTM.<br>
            We use important time-based features like month, weekday, and departure hour<br>
            from real-world flight datasets to train the model. This helps us anticipate<br>
            and alert about potential delays before travel. It’s a powerful example of<br>
            AI in the aviation domain.
        </div>
        <div class='creator-info'>
            Developed by: SHERULLA KHAN AND SWATHI<br>
            Final Year Students (Batch 2026), Gojan School of Business and Technology
        </div>
    </div>
""", unsafe_allow_html=True)

# Side Buttons
st.markdown("""
<div style='display: flex; justify-content: center; margin-top: 2rem;'>
    <a href="/app" target="_self">
        <button class='glow-btn'>🚀 Go To Predict</button>
    </a>
</div>
""", unsafe_allow_html=True)

