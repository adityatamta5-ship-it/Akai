import requests
import streamlit as st

st.set_page_config(
    page_title="Akai 11Labs Studio", page_icon="🎙️", layout="wide"
)
st.title("🎙️ Akai Personal 11Labs Studio (Official API)")

BASE_URL = "https://api." + "elevenlabs.io/v1"

with st.sidebar:
  st.header("🔑 API सेटिंग्स")
  api_key = st.text_input(
      "अपनी ElevenLabs API Key डालें:",
      type="password",
      placeholder="sk_xxxxxxxx...",
  )
  st.info(
      "आपकी API Key पूरी तरह सुरक्षित है और केवल आपके ब्राउज़र सेशन में उपयोग"
      " होती है।"
  )


def fetch_my_voices(key):
  headers = {"xi-api-key": key}
  try:
    res = requests.get(f"{BASE_URL}/voices", headers=headers, timeout=15)
    if res.status_code == 200:
      voices_data = res.json().get("voices", [])
      return {
          f"{v['name']} ({v.get('labels', {}).get('accent', 'AI')})": v[
              "voice_id"
          ]
          for v in voices_data
      }, None
    else:
      return None, f"एरर कोड {res.status_code}: {res.text}"
  except Exception as e:
    return None, str(e)


voices_dict = {}
if api_key:
  voices_dict, err_msg = fetch_my_voices(api_key.strip())
  if not voices_dict:
    st.error(f"❌ समस्या आई: {err_msg}")

text = st.text_area(
    "यहाँ अपनी स्क्रिप्ट लिखें (हिंदी या इंग्लिश):",
    height=180,
    placeholder="यहाँ अपनी कहानी या डायलॉग लिखें...",
)

col1, col2 = st.columns(2)
with col1:
  if voices_dict:
    selected_voice_name = st.selectbox(
        "1. आवाज चुनें (आपके 11Labs अकाउंट की सभी आवाजें):",
        list(voices_dict.keys()),
    )
  else:
    selected_voice_name = st.selectbox(
        "1. आवाज चुनें (पहले बाईं तरफ `>>` से API Key डालें):",
        ["पहले API Key डालें..."],
    )

with col2:
  model_choice = st.selectbox(
      "2. AI मॉडल चुनें:",
      [
          "eleven_multilingual_v2 (हिंदी और इमोशंस के लिए बेस्ट)",
          "eleven_turbo_v2_5 (सबसे तेज़ स्पीड)",
      ],
  )

with st.expander(
    "🎭 इमोशंस और वॉयस कंट्रोल (Stability, Similarity & Style)", expanded=True
):
  c1, c2, c3 = st.columns(3)
  with c1:
    stability = st.slider(
        "Stability (कम करने पर ज्यादा इमोशंस)", 0.0, 1.0, 0.45, 0.05
    )
  with c2:
    similarity = st.slider(
        "Similarity Boost (आवाज की स्पष्टता)", 0.0, 1.0, 0.75, 0.05
    )
  with c3:
    style = st.slider(
        "Style / Emotion (अतिरिक्त भाव व जोश)", 0.0, 1.0, 0.50, 0.05
    )

if st.button("🚀 आवाज जनरेट करें (Generate Voice)", type="primary"):
  if not api_key:
    st.warning("⚠️ कृपया पहले ऊपर बाईं तरफ `>>` पर टैप करके अपनी API Key डालें!")
  elif not text.strip():
    st.warning("⚠️ कृपया कुछ टेक्स्ट लिखें!")
  elif voices_dict:
    with st.spinner("11Labs से स्टूडियो ऑडियो तैयार हो रहा है..."):
      voice_id = voices_dict[selected_voice_name]
      model_id = (
          "eleven_multilingual_v2"
          if "multilingual" in model_choice
          else "eleven_turbo_v2_5"
      )

      url = f"{BASE_URL}/text-to-speech/{voice_id}"
      headers = {
          "Accept": "audio/mpeg",
          "Content-Type": "application/json",
          "xi-api-key": api_key.strip(),
      }
      payload = {
          "text": text,
          "model_id": model_id,
          "voice_settings": {
              "stability": stability,
              "similarity_boost": similarity,
              "style": style,
              "use_speaker_boost": True,
          },
      }

      response = requests.post(url, json=payload, headers=headers)
      if response.status_code == 200:
        with open("akai_11labs.mp3", "wb") as f:
          f.write(response.content)
        st.success("✅ ऑडियो तैयार है!")
        st.audio("akai_11labs.mp3", format="audio/mp3")
        with open("akai_11labs.mp3", "rb") as f:
          st.download_button(
              "⬇️ MP3 डाउनलोड करें",
              f,
              file_name="akai_11labs.mp3",
              mime="audio/mp3",
          )
      else:
        st.error(f"❌ त्रुटि ({response.status_code}): {response.text}")
