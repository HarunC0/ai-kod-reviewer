import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def kodu_incele(kod, dil):
    prompt = f"""Sen uzman bir yazilim gelistiricisin. Asagidaki {dil} kodunu incele:

1. HATALAR: Varsa hatalari listele
2. IYILESTIRME: Kodu daha iyi yapmak icin oneriler
3. PERFORMANS: Performans sorunlari varsa belirt
4. GUVENLIK: Guvenlik aciklari varsa uyar
5. PUAN: Kodu 10 uzerinden puanla

Kod:
{kod}

Turkce yanit ver."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content

st.title("AI Kod Reviewer")
st.write("Kodunu yapistir, yapay zeka hatalari bulsun.")

dil = st.selectbox("Dil sec:", ["Python", "JavaScript", "Java", "C++", "SQL"])
kod = st.text_area("Kodunu buraya yapistir:", height=300)

if st.button("Kodu Incele"):
    if kod.strip():
        with st.spinner("Inceleniyor..."):
            sonuc = kodu_incele(kod, dil)
        st.markdown(sonuc)
    else:
        st.warning("Lutfen kod yapistir!")
