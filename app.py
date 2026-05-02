import streamlit as st

# Configuration de la page
st.set_page_config(page_title="Mission retrouvailles ^^ ", page_icon="🍰")

# Initialisation des variables de progression
if 'etape' not in st.session_state:
    st.session_state.etape = 1
if 'aime_speculoos' not in st.session_state:
    st.session_state.aime_speculoos = None

def passer_etape(nouvelle_etape):
    st.session_state.etape = nouvelle_etape

# --- ÉTAPE 1 : Le Mea Culpa et la fuite du chat ---
if st.session_state.etape == 1:
    st.title("Ton chat le petit malicieux 😈")
    st.write("Coucou Marie ! On est d'accord, je bats des records mondiaux de lenteur pour répondre à tes messages...")
    st.write("Mais j'ai une excellente excuse : je préparais une mission secrète pour fêter la fin de tes partiels et ton retour de Corse :)) ")
    st.write("Alors que tu te balades tranquillement le long des quais de Seine, ta musique dans les oreilles, un drame se produit : ton chat surgit, te chipe ton chou à la vanille préféré, et s'enfuit en sautant sur une moto garée là ! 🏍️💨")
    
    if st.button("Enfourcher une autre moto et le prendre en chasse ! 🏁"):
        passer_etape(2)
        st.rerun()

# --- ÉTAPE 2 : La course poursuite et le test de Bruxelles ---
elif st.session_state.etape == 2:
    st.title("Course poursuite sur les quais 💨")
    st.write("Vitesse grand V sur les pavés ! Tu slalomes entre les touristes et les pigeons. Ton chat, paniqué, commence à jeter des objets de la moto pour te ralentir.")
    st.write("Oui je sais... j'ai légèrement fumé avant de créer cette histoire ahah.Bon retournons à ta mission !")
    st.write("Soudain, il te lance un paquet mystère en provenance directe de Bruxelles...")
    st.write("**Décision rapide :** Que fais-tu face à ce paquet de Spéculoos ?")
    
    # On piège Marie pour savoir si elle aime ça
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Je l'attrape au vol, j'adore ça ! 🍪"):
            st.session_state.aime_speculoos = "Oui"
            passer_etape(3)
            st.rerun()
    with col2:
        if st.button("Je l'esquive, c'est pas mon truc 🙅‍♀️"):
            st.session_state.aime_speculoos = "Non"
            passer_etape(3)
            st.rerun()

# --- ÉTAPE 3 : L'énigme d'Urba ---
elif st.session_state.etape == 3:
    st.title("Face à face avec le félin 🐈")
    
    # Petit message personnalisé selon son choix de spéculoos
    if st.session_state.aime_speculoos == "Oui":
        st.success("Paquet de spéculoos sécurisé sous le bras (très bon choix !), tu parviens enfin à coincer ton chat près de Notre-Dame.")
    else:
        st.info("Après avoir brillamment esquivé les biscuits qui finissent dans la Seine, tu parviens enfin à coincer ton chat près de Notre-Dame.")
        
    st.write("Pour qu'il lâche le précieux chou à la vanille, il exige une réponse à une question de la plus haute importance (c'est un chat très à cheval sur le Code de l'Urbanisme).")
    
    reponse = st.radio(
        "Selon les dernières révisions du PLU, où a-t-il le droit de construire sa nouvelle litière ?",
        [
            "Choisis une réponse...",
            "Dans la litière actuelle (Zone non constructible)", 
            "Sur ton oreiller (Zone d'Aménagement Concerté - ZAC)", 
            "Dans la boîte du chou à la vanille"
        ]
    )
    
    if st.button("Valider la réponse !"):
        if reponse == "Sur ton oreiller (Zone d'Aménagement Concerté - ZAC)":
            st.success("Bonne réponse ! (Même si c'est tragique pour ton oreiller mdrr et que mes connaissances juridique sont limitées). Ton chat te rend enfin ton chou à la vanille ! 🥯")
            st.balloons()
            passer_etape(4)
            st.rerun()
        elif reponse != "Choisis une réponse...":
            st.error("Ton chat te regarde avec mépris. Essaie encore !")

# --- ÉTAPE 4 : Le Calendrier ---
elif st.session_state.etape == 4:
    st.title("Victoire ! 🎉")
    st.write("Maintenant que tu as récupéré ton précieux chou, que tes partiels sont derrière toi et qu'on doit rattraper 5 ans de retard après cette course de moto... il est temps d'aller fêter ça !")
    st.write("Dis-moi quand tu es disponible entre la semaine du 22 et celle du 29 juin :")
    
    # Les deux semaines couvertes
    jours_dispos = [
        "Semaine 1 : Lundi 22 juin", "Semaine 1 : Mardi 23 juin", "Semaine 1 : Mercredi 24 juin", 
        "Semaine 1 : Jeudi 25 juin", "Semaine 1 : Vendredi 26 juin", "Week-end du 27-28 juin", 
        "Semaine 2 : Lundi 29 juin", "Semaine 2 : Mardi 30 juin", "Semaine 2 : Mercredi 1er juillet",
        "Semaine 2 : Jeudi 2 juillet", "Semaine 2 : Vendredi 3 juillet", "Week-end du 4-5 juillet"
    ]
    
    choix_dates = st.multiselect("Sélectionne toutes tes disponibilités :", jours_dispos)
    
    if st.button("Envoyer mes dispos !"):
        if len(choix_dates) > 0:
            st.success("C'est noté ! J'attends ça avec impatience. 😉")
            
            # Message final qui rappelle la blague des messages en retard
            st.info(" Fais-moi un petit message avec les dates que tu as choisies... Promis, cette fois-ci, je réponds avant 2031 !")
            
            # Petit mémo pour toi (qui s'affiche pour elle)
            if st.session_state.aime_speculoos == "Oui":
                st.caption("*(Note pour l'organisateur : penser à ramener les spéculoos de Bruxelles).*")
            else:
                st.caption("*(Note pour l'organisateur : annuler la commande de spéculoos).*")
                
        else:
            st.warning("N'oublie pas de sélectionner au moins un jour !")
