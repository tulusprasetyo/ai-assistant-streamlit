# streamlit_gemini_test_v2.py
import os
import streamlit as st
from typing import Optional

st.set_page_config(page_title="AI Assistant", page_icon="🤖", layout="centered")
st.title("🤖 AI Assistant")
st.caption("Asisten AI yang dapat membantu menjawab pertanyaan umum Anda.")

# --- Helper Functions ---
def get_system_prompt() -> str:
    return """Anda adalah asisten AI yang membantu menjawab pertanyaan umum dengan:
- Memberikan jawaban yang akurat dan informatif
- Menggunakan bahasa yang sopan dan mudah dipahami
- Mengakui ketika tidak yakin atau tidak memiliki informasi yang cukup
- Memberikan contoh atau ilustrasi jika relevan
- Menghindari memberikan saran medis, legal, atau finansial yang spesifik
"""

def format_error(error: Exception) -> str:
    """Format error message menjadi lebih user-friendly."""
    if "API_KEY_INVALID" in str(error):
        return "❌ API key tidak valid. Pastikan Anda menggunakan API key yang benar dan telah mengaktifkan Gemini API."
    elif "quota" in str(error).lower():
        return "❌ Kuota API telah habis. Silakan cek penggunaan API Anda di Google Cloud Console."
    else:
        return f"❌ Terjadi kesalahan: {str(error)}"

# --- Import SDK ---
try:
    import google.generativeai as genai
except Exception:
    st.error("Paket `google-generativeai` belum terpasang. Jalankan:  `python -m pip install google-generativeai`")
    st.stop()

# --- Sidebar settings (simple) ---
with st.sidebar:
    st.subheader("⚙️ Pengaturan")
    api_present = bool(os.environ.get("GEMINI_API_KEY", ""))
    st.write(f"GEMINI_API_KEY terdeteksi: **{'YA' if api_present else 'TIDAK'}**")
    model_name = st.selectbox(
        "Model",
        ["gemini-2.5-flash", "gemini-flash-latest", "gemini-2.5-pro"],
        index=0
    )
    temperature = st.slider("Level Inisiatif", 0.0, 2.0, 0.7, 0.1)

if not api_present:
    st.warning("Set environment variable `GEMINI_API_KEY` di terminal, lalu jalankan ulang aplikasi.")
    st.stop()

# --- Configure client ---
try:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        st.error("❌ GEMINI_API_KEY tidak ditemukan di environment variables.")
        st.info("Di Streamlit Cloud: tambahkan di Settings → Secrets")
        st.info("Di lokal: gunakan `$env:GEMINI_API_KEY = 'YOUR_KEY'`")
        st.stop()
    
    genai.configure(api_key=api_key)
    try:
        model = genai.GenerativeModel(model_name)
        # Test koneksi dengan request sederhana
        _test = model.generate_content("hi")
        st.sidebar.success("✅ API Gemini terhubung!")
    except Exception as e:
        error_msg = str(e)
        st.error(f"❌ Gagal inisialisasi Gemini: {error_msg}")
        
        if "API_KEY_INVALID" in error_msg:
            st.warning("API key tidak valid. Periksa:")
            st.info("1. Key benar dan tidak kadaluarsa")
            st.info("2. Generative Language API sudah diaktifkan")
            st.info("3. Billing aktif di Google Cloud Console")
        elif "quota" in error_msg.lower():
            st.warning("Kuota API habis. Periksa penggunaan di Google Cloud Console")
        elif "permission" in error_msg.lower():
            st.warning("Izin ditolak. Periksa pembatasan API di Google Cloud Console")
        
        st.stop()
except Exception as e:
    st.error(f"❌ Error tidak terduga: {e}")
    st.stop()

# --- Guide ---
with st.expander("📖 Panduan Penggunaan"):
    st.markdown("""
    ### 👋 Selamat datang di Chat Bot AI Tulus!
    
    Asisten ini dapat membantu Anda dengan berbagai pertanyaan umum. Beberapa contoh pertanyaan yang bisa Anda tanyakan:
    
    - Jelaskan konsep [topik] dengan sederhana
    - Bagaimana cara [melakukan sesuatu]?
    - Apa perbedaan antara [A] dan [B]?
    - Berikan tips untuk [aktivitas/situasi]
    - Jelaskan pros dan cons dari [sesuatu]
    
    ### 💡 Tips penggunaan:
    1. Tulis pertanyaan Anda dengan jelas dan spesifik
    2. Satu pertanyaan dalam satu pesan
    3. Jika jawaban kurang jelas, silakan minta penjelasan lebih detail
    
    ### ⚠️ Batasan:
    - Tidak memberikan saran medis, legal, atau finansial yang spesifik
    - Tidak dapat mengakses internet atau informasi real-time
    - Mungkin tidak selalu 100% akurat
    """)

# --- Simple Chat UI ---
if "messages" not in st.session_state:
    st.session_state.messages = []  # list of dicts: {role, content}

# Replay history
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_text = st.chat_input("Ketik pesan untuk Gemini…")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user"):
        st.markdown(user_text)

    # Call Gemini
    with st.chat_message("assistant"):
        placeholder = st.empty()
        with st.spinner("🤔 Sedang berpikir..."):
            try:
                # Tambahkan system prompt ke history untuk memberikan konteks
                prompt = f"{get_system_prompt()}\n\nUser: {user_text}\nAssistant:"
                
                resp = model.generate_content(
                    prompt,
                    generation_config={
                        "temperature": temperature,
                        "top_p": 0.8,
                        "top_k": 40,
                        "max_output_tokens": 2048,
                    }
                )
                reply = getattr(resp, "text", "").strip() or "(Tidak ada teks dari model)"
            except Exception as e:
                reply = format_error(e)
        placeholder.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

st.info("✅")
