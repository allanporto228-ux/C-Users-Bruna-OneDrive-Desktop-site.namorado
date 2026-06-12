import streamlit as st
import os

# Configuração da página romântica
st.set_page_config(page_title="Para a Minha Esposa ❤️", page_icon="💖", layout="centered")

# TÍTULO PRINCIPAL
st.title("Feliz Dia dos Namorados, Minha Vida! Eu te amo muito 🌹")
st.write("---")

# MENSAGEM DE ABERTURA
st.markdown("### Oi Meu amor, quero agradecer tudo o que você tem feito por mim por sempre me apoiar em tudo, por acreditar em mim mesmo nos momentos mais dificeis, eu te amo muito você é tudo para mim obrigado por ser minha melhor amiga por ser minha companheira.. te amo mil milhões.")
st.write("---")

# 🎵 PLAYER DE MÚSICA (Versão à prova de falhas)
st.write("🎵 **Dê o play para ouvir nossa música enquanto vê nosso site:**")

if os.path.exists("musica.mp3"):
    st.audio("musica.mp3", format="audio/mp3")
elif os.path.exists("musica.mp3.mp3"):
    st.audio("musica.mp3.mp3", format="audio/mp3")
elif os.path.exists("musica.mp4"):
    st.audio("musica.mp4", format="audio/mp4")
elif os.path.exists("musica.m4a"):
    st.audio("musica.m4a", format="audio/m4a")
else:
    st.warning("Ainda não encontrei o arquivo de áudio. Verifique se ele está na pasta 'franciele'.")

st.write("---")

st.write("---")

# --- ÁLBUM DE FOTOS DINÂMICO ---
st.write("## 📸 Nossas Memórias Juntas")

# Lista de fotos usando o nome real (.jpg.jpg) do seu Windows
lista_fotos = [
    {"arquivo": "foto1.jpg.jpg", "legenda": "Olhar para essa foto me lembra o quanto eu já era feliz ao seu lado. Cada sorriso contigo é único. 🥰"},
    {"arquivo": "foto2.jpg.jpg", "legenda": "Cada momento com você foi de tirar o fôlego, te amo muito! ❤️"},
    {"arquivo": "foto3.jpg.jpg", "legenda": "Mais um capítulo lindo da nossa história... ✨"},
    {"arquivo": "foto4.jpg.jpg", "legenda": "Minha companheira de todas as horas. 💖"},
    {"arquivo": "foto5.jpg.jpg", "legenda": "Obrigado por caminhar do meu lado. 🌹"},
]

# Esse laço percorre a lista e mostra as fotos que existirem na pasta
for foto in lista_fotos:
    if os.path.exists(foto["arquivo"]):
        st.image(foto["arquivo"], use_container_width=True)
        st.write(f"✨ *{foto['legenda']}*")
        st.write("---")

# Mensagem Final Marcante
st.markdown("### 🥂 Que venham muitos outros anos e memórias ao seu lado. Você é o amor da minha vida!")

# Balões românticos para celebrar!
st.balloons()