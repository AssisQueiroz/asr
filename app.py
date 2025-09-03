import streamlit as st
import random
import base64

# -------------------------
# Estado
# -------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"
if "sentimento" not in st.session_state:
    st.session_state.sentimento = None
if "feedback" not in st.session_state:
    st.session_state.feedback = None

# -------------------------
# Page config (WIDE = marcado por padrão)
# -------------------------
st.set_page_config(page_title="Feedback de Sentimento", page_icon="🙂", layout="wide")

# -------------------------
# CSS (sem mexer na largura dos botões)
# -------------------------
st.markdown("""
<style>
.main-title { text-align:center; font-size:28px; color:#FF8C00; font-weight:700; margin: 0 0 1rem; }
.stButton > button {
    background-color:#e0f0ff !important;
    color:#2563eb !important;
    font-size:18px !important;
    font-weight:700 !important;
    padding:0.8em !important;
    border-radius:12px !important;
    margin: .35rem 0 !important;
}
.footer-container { text-align:center; margin-top:2.5rem; }
.footer-text { font-size:18px; font-weight:700; color:#FF8C00; margin-bottom:1rem; }
.footer-logo img { max-width:150px; width:100%; height:auto; display:block; margin:0 auto; }
</style>
""", unsafe_allow_html=True)

# -------------------------
# Funções
# -------------------------
def go_to_feedback(sentimento):
    st.session_state.sentimento = sentimento
    st.session_state.feedback = random.choice(
        feedbacks.get(sentimento, ["Não há feedback disponível."])
    )
    st.session_state.page = "feedback"
    st.rerun()

def load_image_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# -------------------------
# Feedbacks
# -------------------------
feedbacks = {
    "feliz": ["Sorria, a felicidade é contagiante."],
    "triste": ["Você é mais forte do que imagina."],
    "ansioso": ["Respire fundo, você está seguro agora."],
    "motivado": ["Levante-se e faça acontecer."],
    "calmo": ["Que bom que você está calmo, isso é ótimo."],
    "grato": ["A gratidão transforma qualquer dia."],
    "cansado": ["Você merece descansar."],
    "confuso": ["A confusão é parte do processo de aprender algo novo."],
    "confiante": ["Acredite na sua força interior."],
    "esperançoso": ["Sempre há um amanhã melhor."],
    "animado": ["Hoje é um dia cheio de possibilidades!"],
    "leve": ["Respire fundo e sinta a leveza."],
    "realizado": ["Você conquistou algo incrível hoje."],
    "inspirado": ["Acredite no poder que existe dentro de você."],
    "estressado": ["Respire fundo: você é maior que o estresse."],
    "sozinho": ["Você nunca está realmente sozinho."]
}

# -------------------------
# Opções
# -------------------------
opcoes = [
    {"emoji": "😊", "label": "Feliz", "key": "feliz"},
    {"emoji": "😞", "label": "Triste", "key": "triste"},
    {"emoji": "😰", "label": "Ansioso", "key": "ansioso"},
    {"emoji": "💪", "label": "Motivado", "key": "motivado"},
    {"emoji": "😌", "label": "Calmo", "key": "calmo"},
    {"emoji": "🙏", "label": "Grato", "key": "grato"},
    {"emoji": "😴", "label": "Cansado", "key": "cansado"},
    {"emoji": "🤔", "label": "Confuso", "key": "confuso"},
    {"emoji": "😎", "label": "Confiante", "key": "confiante"},
    {"emoji": "🌅", "label": "Esperançoso", "key": "esperançoso"},
    {"emoji": "🤩", "label": "Animado", "key": "animado"},
    {"emoji": "🍃", "label": "Leve", "key": "leve"},
    {"emoji": "🏆", "label": "Realizado", "key": "realizado"},
    {"emoji": "✨", "label": "Inspirado", "key": "inspirado"},
    {"emoji": "😣", "label": "Estressado", "key": "estressado"},
    {"emoji": "🌙", "label": "Sozinho", "key": "sozinho"}
]

# -------------------------
# Home
# -------------------------
if st.session_state.page == "home":
    st.markdown("<div class='main-title'>Setembro Amarelo - Falar é a melhor solução</div>", unsafe_allow_html=True)

    # 4 colunas exatamente iguais
    for i in range(0, len(opcoes), 4):
        c1, c2, c3, c4 = st.columns(4, gap="small")
        for col, opcao in zip((c1, c2, c3, c4), opcoes[i:i+4]):
            with col:
                # use_container_width => ocupa 100% da coluna (mesma largura)
                if st.button(f"{opcao['emoji']} {opcao['label']}",
                             key=opcao["key"],
                             use_container_width=True):
                    go_to_feedback(opcao["key"])

    # Footer
    try:
        encoded = load_image_base64("tga123.png")
        st.markdown(
            f"""
            <div class="footer-container">
                <div class="footer-text">Cada resposta é única e exclusiva para você</div>
                <div class="footer-logo">
                    <img src="data:image/png;base64,{encoded}">
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    except Exception:
        st.markdown(
            """
            <div class="footer-container">
                <div class="footer-text">Cada resposta é única e exclusiva para você</div>
            </div>
            """,
            unsafe_allow_html=True
        )

# -------------------------
# Feedback
# -------------------------
elif st.session_state.page == "feedback":
    emoji = next(o['emoji'] for o in opcoes if o['key'] == st.session_state.sentimento)
    st.markdown(
        f"<h2 style='text-align: center; font-size: 28px; color: #2563eb;'>Você escolheu: {st.session_state.sentimento.capitalize()} {emoji}</h2>",
        unsafe_allow_html=True
    )
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(
        f"<div style='font-size:22px; font-weight:600; color:#2563eb; text-align:center; margin-top:25px;'>{st.session_state.feedback}</div>",
        unsafe_allow_html=True
    )
