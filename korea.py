import streamlit as st
import random

# Kamus kata benda Korea -> Indonesia
korean_words = {
    "책": "buku",
    "연필": "pensil",
    "펜": "pena",
    "노트": "buku tulis",
    "의자": "kursi",
    "책상": "meja",
    "창문": "jendela",
    "문": "pintu",
    "침대": "tempat tidur",
    "램프": "lampu",
    "전화기": "telepon",
    "컴퓨터": "komputer",
    "시계": "jam",
    "신발": "sepatu",
    "셔츠": "kemeja",
    "바지": "celana",
    "모자": "topi",
    "가방": "tas",
    "컵": "gelas",
    "접시": "piring"
}

st.title("🇰🇷 Game Tebak Kata Benda Korea → Indonesia")
st.write("Tebak arti kata dalam bahasa Indonesia! Klik **Next** untuk mendapatkan kata baru.")
st.markdown("---")

# Simpan skor dan kata saat ini di session_state agar tidak hilang tiap submit
if "score" not in st.session_state:
    st.session_state.score = 0
if "question" not in st.session_state:
    st.session_state.question = random.choice(list(korean_words.items()))
if "answered" not in st.session_state:
    st.session_state.answered = False

korean, indonesian = st.session_state.question

st.subheader(f"❓ Apa arti kata: **{korean}** ?")

# Input jawaban
jawaban = st.text_input("Jawaban kamu:", key="jawaban_input").strip().lower()

# Tombol cek jawaban
if st.button("Periksa Jawaban"):
    if jawaban:
        if jawaban == indonesian:
            st.success("✅ Benar!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Salah! Jawaban yang benar adalah **{indonesian}**.")
        st.session_state.answered = True
    else:
        st.warning("Masukkan jawaban dulu ya!")

# Tombol next untuk lanjut ke kata berikutnya
if st.session_state.answered:
    if st.button("Next"):
        st.session_state.question = random.choice(list(korean_words.items()))
        st.session_state.answered = False
        st.session_state.jawaban_input = ""

# Tampilkan skor
st.markdown("---")
st.write(f"**Skor kamu:** {st.session_state.score}")
