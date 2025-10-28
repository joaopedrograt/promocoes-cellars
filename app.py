import streamlit as st
import os

# --- CONFIGURAÇÕES DA PÁGINA ---
st.set_page_config(page_title="Promoções Cellars", layout="wide")

# --- CABEÇALHO COM LOGO ---
logo_path = "logo_cellars.png"
if os.path.exists(logo_path):
    col1, col2 = st.columns([1, 5])
    with col1:
        st.image(logo_path, use_container_width=True)
    with col2:
        st.title("🍷 Promoções Cellars")
        st.write("Acompanhe aqui todas as promoções ativas por categoria:")
else:
    st.title("🍷 Promoções Cellars")
    st.warning("⚠️ Logo não encontrada. Verifique se 'logo_cellars.png' está na pasta principal.")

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

# --- PASTA SELECIONADA ---
pasta = categorias[categoria]

if not os.path.exists(pasta):
    st.warning(f"🚫 Nenhuma pasta encontrada para a categoria '{categoria}'.")
else:
    imagens = [img for img in os.listdir(pasta) if img.lower().endswith((".png", ".jpg", ".jpeg"))]
    if not imagens:
        st.info("⚠️ Ainda não há imagens nesta categoria.")
    else:
        cols = st.columns(3)
        for i, img in enumerate(imagens):
            caminho_img = os.path.join(pasta, img)
            if os.path.exists(caminho_img):
                with cols[i % 3]:
                    st.image(caminho_img, use_container_width=True)
                    st.caption(img)
            else:
                st.error(f"Imagem não encontrada: {caminho_img}")

