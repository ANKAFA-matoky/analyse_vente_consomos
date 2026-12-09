import streamlit as st

def render():
    # Header
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Bienvenue sur <span>COSMOS</span></h1><p class="subtitle">Analyse des Ventes de Matériel Informatique</p></div></div><div class="header-right"><span class="badge">Data Science</span><span class="badge">v1.0</span></div></div>""", unsafe_allow_html=True)

    # Landing Page
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""<div class="card"><div class="card-title">Bienvenue sur COSMOS Data Science</div><p style="color:#4a5568; line-height:1.6;">Cette application vous permet d'analyser les données de vente de matériel informatique de manière simple et efficace. Suivez les étapes ci-dessous pour commencer.</p></div>""", unsafe_allow_html=True)

        # Grille des étapes — en colonnes Streamlit natives pour éviter les blocs code
        e1, e2, e3, e4 = st.columns(4)
        with e1:
            st.markdown("""<div style="background:#f7f8fa;padding:1rem;border-radius:12px;text-align:center;"><p style="font-weight:600;margin:0;">Étape 1</p><p style="font-size:0.85rem;color:#718096;margin:0;">Charger les données</p></div>""", unsafe_allow_html=True)
        with e2:
            st.markdown("""<div style="background:#f7f8fa;padding:1rem;border-radius:12px;text-align:center;"><p style="font-weight:600;margin:0;">Étape 2</p><p style="font-size:0.85rem;color:#718096;margin:0;">Nettoyer les données</p></div>""", unsafe_allow_html=True)
        with e3:
            st.markdown("""<div style="background:#f7f8fa;padding:1rem;border-radius:12px;text-align:center;"><p style="font-weight:600;margin:0;">Étape 3</p><p style="font-size:0.85rem;color:#718096;margin:0;">Analyser les données</p></div>""", unsafe_allow_html=True)
        with e4:
            st.markdown("""<div style="background:#f7f8fa;padding:1rem;border-radius:12px;text-align:center;"><p style="font-weight:600;margin:0;">Étape 4</p><p style="font-size:0.85rem;color:#718096;margin:0;">Créer un modèle</p></div>""", unsafe_allow_html=True)

        st.write("")

        # Boutons d'action rapide
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button("Commencer l'analyse", width='stretch'):
                st.session_state.page = "Chargement"
                st.rerun()
        with btn_col2:
            if st.button("Voir le rapport", width='stretch'):
                st.session_state.page = "Rapport"
                st.rerun()

    with col2:
        st.markdown("""<div class="card"><div class="card-title">A propos</div><p style="color:#4a5568;font-size:0.9rem;line-height:1.6;"><strong>COSMOS</strong> est une solution d'analyse de données dédiée aux ventes de matériel informatique.</p><hr style="border:1px solid #e8ecf1;margin:1rem 0;"/><p style="color:#4a5568;font-size:0.9rem;margin:0;"><strong>Fonctionnalités :</strong></p><ul style="color:#4a5568;font-size:0.9rem;padding-left:1.2rem;"><li>Chargement CSV / Excel</li><li>Nettoyage automatique</li><li>Analyse et visualisation</li><li>Modeles predictifs</li><li>Rapport complet</li></ul></div>""", unsafe_allow_html=True)

        # Statistiques rapides si données chargées
        if st.session_state.get('df') is not None:
            df = st.session_state.df
            st.markdown(f"""<div class="card" style="margin-top:1rem;"><div class="card-title">Données chargées</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:0.5rem;"><div><p style="font-size:0.8rem;color:#718096;margin:0;">Lignes</p><p style="font-weight:700;font-size:1.1rem;margin:0;">{len(df):,}</p></div><div><p style="font-size:0.8rem;color:#718096;margin:0;">Colonnes</p><p style="font-weight:700;font-size:1.1rem;margin:0;">{len(df.columns)}</p></div></div></div>""", unsafe_allow_html=True)
