import streamlit as st
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download once
nltk.download('vader_lexicon')

sia = SentimentIntensityAnalyzer()

# Page config
st.set_page_config(page_title="Mood Music AI", page_icon="🎵", layout="centered")

# 🎨 Advanced UI Styling
st.markdown("""
<style>
.main {
    background-color: #0e1117;
    color: white;
}
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #aaa;
    margin-bottom: 30px;
}
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 12px;
    margin-top: 15px;
}
.button {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🎵 Mood-Based Music AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart music recommendations based on your emotions</div>', unsafe_allow_html=True)

# Mood Detection
def detect_mood(text):
    score = sia.polarity_scores(text)

    if score['compound'] >= 0.5:
        return "happy 😊"
    elif score['compound'] <= -0.5:
        return "sad 😢"
    elif -0.5 < score['compound'] < 0.2:
        return "calm 😌"
    else:
        return "energetic ⚡"

# YouTube video links (handpicked for demo)
def get_videos(mood):
    data = {
        "happy 😊": [
            "https://www.youtube.com/watch?v=ZbZSe6N_BXs",
            "https://www.youtube.com/watch?v=OPf0YbXqDm0",
            "https://www.youtube.com/watch?v=kJQP7kiw5Fk"
        ],
        "sad 😢": [
            "https://www.youtube.com/watch?v=hLQl3WQQoQ0",
            "https://www.youtube.com/watch?v=RgKAFK5djSk",
            "https://www.youtube.com/watch?v=2Vv-BfVoq4g"
        ],
        "calm 😌": [
            "https://www.youtube.com/watch?v=2OEL4P1Rz04",
            "https://www.youtube.com/watch?v=DWcJFNfaw9c",
            "https://www.youtube.com/watch?v=1ZYbU82GVz4"
        ],
        "energetic ⚡": [
            "https://www.youtube.com/watch?v=fLexgOxsZu0",
            "https://www.youtube.com/watch?v=3tmd-ClpJxA",
            "https://www.youtube.com/watch?v=60ItHLz5WEA"
        ]
    }
    return data[mood]

# Input
user_input = st.text_area("💭 How are you feeling today?")

if st.button("🎯 Recommend Songs"):
    if user_input.strip() != "":
        mood = detect_mood(user_input)

        # Mood Display
        st.markdown(f"""
        <div class="card">
        <h3>🎯 Detected Mood: {mood}</h3>
        </div>
        """, unsafe_allow_html=True)

        videos = get_videos(mood)

        st.markdown('<div class="card"><h4>🎶 Recommended Songs:</h4></div>', unsafe_allow_html=True)

        # 🎥 Show multiple videos
        for video in videos:
            st.video(video)

    else:
        st.warning("⚠️ Please enter your mood!")