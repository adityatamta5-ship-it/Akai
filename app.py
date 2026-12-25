
import asyncio
import edge_tts
import streamlit as st

st.set_page_config(
    page_title="Akai Unlimited Voice Studio", page_icon="🎙️", layout="wide"
)
st.title("🎙️ Akai Personal 11Labs Studio (100% Unlimited & Free)")
st.caption("बिना किसी API Key या क्रेडिट लिमिट के अनलिमिटेड टेक्स्ट-टू-स्पीच")

# चुनिंदा प्रीमियम आवाजें (हिंदी, इंडियन इंग्लिश, और विदेशी)
VOICES = {
    "🇮🇳 हिंदी - स्वरा (मधुर महिला - कहानी/ब्लॉग)": "hi-IN-SwaraNeural",
    "🇮🇳 हिंदी - मधुर (गंभीर पुरुष - डॉक्यूमेंट्री)": "hi-IN-MadhurNeural",
    "🇮🇳 Indian English - Neerja (प्रोफेशनल महिला)": "en-IN-NeerjaNeural",
    "🇮🇳 Indian English - Prabhat (स्पष्ट पुरुष)": "en-IN-PrabhatNeural",
    "🇺🇸 US English - Aria (11Labs Rachel जैसा)": "en-US-AriaNeural",
    "🇺🇸 US English - Christopher (भारी फिल्म ट्रेलर)": "en-US-ChristopherNeural",
    "🇺🇸 US English - Jenny (दोस्ताना और खुशमिजाज)": "en-US-JennyNeural",
    "🇺🇸 US English - Guy (न्यूज़ और पॉडकास्ट)": "en-US-GuyNeural",
    "🇬🇧 UK English - Sonia (ब्रिटिश महिला)": "en-GB-SoniaNeural",
    "🇬🇧 UK English - Ryan (ब्रिटिश पुरुष)": "en-GB-RyanNeural",
    "🇵🇰 उर्दू - उज्मा (शायरी और इमोशनल)": "ur-PK-UzmaNeural",
    "🇵🇰 उर्दू - असद (गंभीर आवाज)": "ur-PK-AsadNeural",
}

# इमोशंस की सेटिंग्स (पिच और स्पीड का संतुलन)
EMOTIONS = {
    "😐 सामान्य (Normal)": {"rate": 0, "pitch": 0},
    "😠 गुस्सा / जोश (Angry / Intense)": {"rate": 12, "pitch": 8},
    "😢 दुखी / इमोशनल (Sad / Emotional)": {"rate": -15, "pitch": -6},
    "😨 डरावना / सस्पेंस (Horror / Suspense)": {"rate": -18, "pitch": -16},
    "😊 खुश / उत्साहित (Happy / Excited)": {"rate": 10, "pitch": 10},
    "🤫 फुसफुसाना / धीमा (Whisper / Soft)": {"rate": -20, "pitch": -8},
    "🎙️ भारी कहानीकार (Deep Storyteller)": {"rate": -8, "pitch": -14},
}

text = st.text_area(
    "यहाँ अपनी अनलिमिटेड स्क्रिप्ट लिखें (हिंदी या इंग्लिश):",
    height=200,
    placeholder="यहाँ जितनी चाहें उतनी लंबी कहानी या स्क्रिप्ट लिखें...",
)

col1, col2 = st.columns(2)
with col1:
  selected_voice = st.selectbox(
      "1. आवाज चुनें (Select Voice):", list(VOICES.keys())
  )
with col2:
  selected_emotion = st.selectbox(
      "2. इमोशन चुनें (Select Emotion):", list(EMOTIONS.keys())
  )

with st.expander("⚙️ एडवांस वॉयस सेटिंग्स (Fine-Tune Speed & Pitch)"):
  c1, c2 = st.columns(2)
  with c1:
    extra_rate = st.slider("अतिरिक्त स्पीड (%)", -30, 30, 0)
  with c2:
    extra_pitch = st.slider("अतिरिक्त पिच (Hz)", -20, 20, 0)

async def make_audio(txt, voice_id, rate_s, pitch_s):
  comm = edge_tts.Communicate(txt, voice_id, rate=rate_s, pitch=pitch_s)
  await comm.save("akai_unlimited.mp3")

if st.button("🚀 अनलिमिटेड आवाज जनरेट करें", type="primary"):
  if not text.strip():
    st.warning("⚠️ कृपया पहले कुछ टेक्स्ट लिखें!")
  else:
    with st.spinner("इमोशन के साथ स्टूडियो ऑडियो तैयार हो रहा है..."):
      emo = EMOTIONS[selected_emotion]
      f_rate = max(-50, min(50, emo["rate"] + extra_rate))
      f_pitch = max(-30, min(30, emo["pitch"] + extra_pitch))

      loop = asyncio.new_event_loop()
      asyncio.set_event_loop(loop)
      loop.run_until_complete(
          make_audio(
              text, VOICES[selected_voice], f"{f_rate:+d}%", f"{f_pitch:+d}Hz"
          )
      )

      st.success("✅ आपका अनलिमिटेड ऑडियो तैयार है!")
      st.audio("akai_unlimited.mp3", format="audio/mp3")
      with open("akai_unlimited.mp3", "rb") as f:
        st.download_button(
            "⬇️ MP3 डाउनलोड करें",
            f,
            file_name="akai_unlimited.mp3",
            mime="audio/mp3",
        )
