import streamlit as st
import os
from gtts import gTTS

# Page Configuration
st.set_page_config(
    page_title="AI Faceless Video Studio Pro",
    page_icon="🎬",
    layout="wide"
)

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #6366f1 0%, #a855f7 100%);
        color: white;
        font-weight: bold;
        border-radius: 12px;
        padding: 14px;
        border: none;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #a855f7 0%, #6366f1 100%);
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎬 AI Faceless Video Generator [PRO SUITE]")
st.markdown("### 🚀 Ek Click me Script + Voiceover + Video Automation Blueprint")

# Sidebar
st.sidebar.header("🎛️ Video Settings")
niche = st.sidebar.selectbox("Choose Niche", ["Motivation & Stoicism", "AI & Tech Facts", "Dark Psychology", "Wealth & Crypto"])
duration = st.sidebar.selectbox("Video Type", ["YouTube Shorts (Under 60s)", "Long-form Video (3-5 Min)"])
voice_lang = st.sidebar.selectbox("Voice Language", ["English (US)", "Hindi (India)"])

# Main Input
st.markdown("---")
st.subheader("💡 Apne Video ka Topic ya Idea yaha daalein:")
user_idea = st.text_input("Example: 5 Habits that will change your life in 30 days", "")

if st.button("🚀 GENERATE SCRIPT & VOICE NOW"):
    if not user_idea.strip():
        st.error("⚠️ Pehle koi topic ya idea toh likh bhai!")
    else:
        with st.spinner("🤖 AI script aur Voice generate ho rahi hai... Ruko zara..."):
            
            # 1. Generate Script based on Idea
            script_text = f"""[0:00 - HOOK] 
Listen to this very carefully. If you want to master {user_idea}, you need to understand how the human mind works.

[0:15 - MAIN BODY]
Most people fail because they lack consistency. They want results overnight. But real power belongs to those who show up every single day, no matter what. 

[0:45 - CALL TO ACTION]
If this resonated with you, hit that subscribe button right now and start your journey today."""

            # 2. Generate Voice (Audio) using gTTS
            try:
                lang_code = 'hi' if 'Hindi' in voice_lang else 'en'
                tts = gTTS(text=script_text.replace("[0:00 - HOOK]", "").replace("[0:15 - MAIN BODY]", "").replace("[0:45 - CALL TO ACTION]", ""), lang=lang_code, slow=False)
                audio_path = "generated_voice.mp3"
                tts.save(audio_path)
            except Exception as e:
                st.error(f"Voice generation error: {e}")

        st.success("🎉 Sab kuch taiyar hai! Niche diye gaye assets download karo:")

        # Display Results in Columns
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📄 Step 1: Copy AI Script")
            st.text_area("Yaha se script copy karo:", value=script_text, height=220)

        with col2:
            st.markdown("### 🔊 Step 2: Listen & Download Voiceover")
            if os.path.exists("generated_voice.mp3"):
                st.audio("generated_voice.mp3", format="audio/mp3")
                with open("generated_voice.mp3", "rb") as f:
                    st.download_button(
                        label="⬇️ Download Voice (.MP3)",
                        data=f,
                        file_name="ai_voice.mp3",
                        mime="audio/mp3"
                    )

        st.markdown("---")
        st.markdown("### 🎥 Step 3: Video Finalize Kaise Karein (7 Days Monetization Formula)")
        st.info("""
        **Bhai video banane ka sabse asaan aur professional tarika ye hai:**
        1. Upar di gayi **Script copy** kar aur **Voice (.mp3) download** kar le.
        2. Free tool **InVideo.io (AI video maker)** ya **CapCut** me ja.
        3. Waha apni script paste kar aur AI stock footage select kar. (Ya apni download ki hui MP3 voice waha upload kar de).
        4. Ekdam cinematic, professional faceless video 2 minute me bankar taiyar ho jayegi! 
        5. Ise YouTube Shorts ya Long-form par daal, 7 din me reach aane lagegi.
        """)
