import streamlit as st
import time

# --- CONFIGURATION ET STYLE ---
st.set_page_config(page_title="Mission retrouvailles ^^", page_icon="🍰", layout="centered")

# Injection de CSS pour un look "Master de Droit Chic & Fun"
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #fff5e6 0%, #e6f2ff 100%);
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #ffaa00;
        color: white;
        font-weight: bold;
        border: none;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ffcc66;
        transform: scale(1.02);
    }
    h1 {
        color: #003366;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .status-box {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- INITIALISATION ---
if 'etape' not in st.session_state:
    st.session_state.etape = 1
if 'aime_speculoos' not in st.session_state:
    st.session_state.aime_speculoos = None

def passer_etape(nouvelle_etape):
    st.session_state.etape = nouvelle_etape

# --- BARRE DE PROGRESSION ---
progression = {1: 0, 2: 33, 3: 66, 4: 100}
st.progress(progression[st.session_state.etape])

# --- ÉTAPE 1 : L'INTRO ---
if st.session_state.etape == 1:
    st.title("Ton chat le petit malicieux 😈")
    
    with st.container():
        st.markdown('<div class="status-box">', unsafe_allow_html=True)
        st.subheader("Rapport de situation :")
        st.write("📍 **Lieu :** Quais de Seine, Paris")
        st.write("👤 **Cible :** Marie, experte (oui oui je pèse mes mots mdrr) en Droit Urba")
        st.write("⚠️ **Alerte :** Son chat a été aperçu fuyant avec un chou à la vanille, comme par hasard.")
        st.markdown('</div>', unsafe_allow_html=True)

    st.info("C'est vrai, je réponds lentement... Mais là, c'est une urgence nationale (au minimum mdrr).")
    
    st.write("Tu es sur les quais, ta musique dans les oreilles (là on est pas mal)... Quand soudain, ton chat(bien malicieux le polisson) saute sur une moto (logique tu me diras) et s'enfuit avec ton dessert !")
    
    if st.button("Lancer la course-poursuite à moto ! 🏍️💨"):
        with st.spinner("Mise en route du moteur..."):
            time.sleep(1)
            passer_etape(2)
            st.rerun()

# --- ÉTAPE 2 : LA POURSUITE (MOTO + SPECULOOS) ---
elif st.session_state.etape == 2:
    st.title("🏍️ Fast & Furious : Essayes de ne pas mourir")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.write("Tu slalomes entre les voitures de police et les pigeons parisiens.")
        st.write("Ton chat, en plein excès de vitesse (on reste dans une réalité totale), se retourne et te lance un **projectile venu de Bruxelles** pour te déstabiliser !")
    with col2:
        st.title("🍪??")

    st.warning("C'est un paquet de Spéculoos ! Que fais-tu ?")
    
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Je l'attrape, j'adore ! 😋"):
            st.session_state.aime_speculoos = "Oui"
            passer_etape(3)
            st.rerun()
    with c2:
        if st.button("Esquive ! Pas fan... 🙅‍♀️"):
            st.session_state.aime_speculoos = "Non"
            passer_etape(3)
            st.rerun()

# --- ÉTAPE 3 : LE FACE À FACE JURIDIQUE ---
elif st.session_state.etape == 3:
    st.title("Marie, as tu vraiment bossée ?")
    
    st.write("Tu as coincé ton chat devant Notre-Dame. Il s'arrête, descend de la moto et sort un exemplaire du Code de l'Urbanisme.")
    
    if st.session_state.aime_speculoos == "Oui":
        st.success("Le paquet de spéculoos est sain et sauf dans ta poche.")
    
    st.markdown("""
    <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-left: 5px solid #003366;">
    <b>Le Chat :</b> "Miaou (Marie), si tu veux revoir ton chou (for suure), prouve-moi que tu n'as pas dormi pendant tes partiels (ou fais semblant de travailler du moins)..."
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    reponse = st.radio(
        "Question : Dans quelle zone du PLU peut-il installer sa litière géante ?",
        ["...", "Zone Naturelle (N)", "Zone d'Aménagement Concerté (Sur ton oreiller)", "Zone Urbaine de Choux (ZC)"]
    )
    
    if st.button("Soumettre le dossier juridique"):
        if "oreiller" in reponse:
            st.balloons()
            st.success("Victoire (même si j'ai douté...) ! Ton chat s'incline devant ton savoir (et moi aussi). Il te rend le chou (un peu écrasé, mais vanillé).")
            time.sleep(2)
            passer_etape(4)
            st.rerun()
        elif reponse != "...":
            st.error("Ton chat demande un recours en cassation. Réessaie !")

# --- ÉTAPE 4 : LE CALENDRIER ---
elif st.session_state.etape == 4:
    st.title(" Calendrier déverrouillé")
    if hasattr(st, "confetti"):
        st.confetti()
    else:
        st.snow()
    
    st.write("Après 5 ans de silence, la mission est un succès. Maintenant, le plus dur : trouver un créneau.")
    
    st.markdown("### Tes dispos pour Paris :p :")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.info("Semaine du 22 Juin")
        d1 = st.multiselect("Jours dispos (S1) :", ["Lun 22", "Mar 23", "Mer 24", "Jeu 25", "Ven 26", "Week-end"])
    with col_b:
        st.info("Semaine du 29 Juin")
        d2 = st.multiselect("Jours dispos (S2) :", ["Lun 29", "Mar 30", "Mer 1", "Jeu 2", "Ven 3", "Week-end"])

    if st.button("Valider et m'envoyer le signal "):
        if d1 or d2:
            st.success("Signal envoyé ! Promis, je réponds avant 2031 cette fois. 😉")
            if st.session_state.aime_speculoos == "Oui":
                st.write("🍫 *Note secrète : La cargaison de Bruxelles est confirmée.*")
        else:
            st.warning("Sélectionne au moins une date pour débloquer la suite !")
