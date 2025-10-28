import streamlit as st
import os

# --- CONFIGURAÇÕES DA PÁGINA ---
st.set_page_config(page_title="Promoções Cellars", layout="wide")

st.title("🍷 Promoções Cellars")
st.write("Selecione uma categoria para ver as promoções atuais:")

# --- DEFINIÇÃO DAS CATEGORIAS ---
categorias = {
    "Cervejas": "imagens/Cervejas",
    "Chopps": "imagens/Chopps",
    "Kits e Copos": "imagens/KitsCopos",
    "Gourmet": "imagens/Gourmet",
    "Vinhos/Espumantes": "imagens/VinhosEspumantes",
    "Destilados": "imagens/Destilados",
    "Próximos ao Vencimento": "imagens/ProximosVencimento",
    "Novidades/Destaques": "imagens/NovidadesDestaques",
}

# --- MENU LATERAL ---
categoria = st.sidebar.selectbox("📂 Escolha a categoria", list(categorias.keys()))

# --- CAMINHO DA PASTA SELECIONADA ---
pasta = categorias[categoria]

if not os.path.exists(pasta):
    st.warning("🚫 Nenhuma promoção disponível nesta categoria ainda.")
else:
    imagens = [img for img in os.listdir(pasta) if img.lower().endswith((".png", ".jpg", ".jpeg"))]
    if not imagens:
        st.info("⚠️ Ainda não há imagens nesta categoria.")
    else:
        cols = st.columns(3)
        for i, img in enumerate(imagens):
            caminho_img = os.path.join(pasta, img)
            with cols[i % 3]:
                st.image(caminho_img, use_container_width=True)
                st.caption(img)
