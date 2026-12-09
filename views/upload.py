import streamlit as st
import pandas as pd
from utils import charger_donnees

def render():
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Chargement des <span>Donnees</span></h1><p class="subtitle">Importez votre fichier CSV ou Excel</p></div></div></div>""", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""<div class="card"><div class="card-title">Importer un fichier</div><div class="upload-zone"><p class="upload-title">Glissez-deposez votre fichier</p><p class="upload-subtitle">ou utilisez le bouton ci-dessous</p><p class="upload-formats">CSV, Excel (.xlsx, .xls)</p></div></div>""", unsafe_allow_html=True)

        fichier = st.file_uploader(
            "Choisir un fichier",
            type=['csv', 'xlsx', 'xls'],
            label_visibility="collapsed"
        )

        if fichier is not None:
            df, message = charger_donnees(fichier)
            if df is not None:
                st.session_state.df = df
                st.session_state.df_clean = None
                st.success(f"Fichier charge avec succes ! {len(df)} lignes, {len(df.columns)} colonnes")
            else:
                st.error(f"Erreur : {message}")

        # Apercu si données chargées
        if st.session_state.get('df') is not None:
            df = st.session_state.df
            if fichier is None:
                st.info(f"Donnees actives : {len(df)} lignes, {len(df.columns)} colonnes")
            with st.expander("Apercu des donnees", expanded=True):
                st.dataframe(df.head(20), width='stretch')

    with col2:
        st.markdown("""<div class="card"><div class="card-title">Format attendu</div><p style="font-size:0.9rem;color:#4a5568;">Colonnes recommandees :</p><ul style="font-size:0.85rem;color:#4a5568;padding-left:1.2rem;"><li>Date_Vente (date)</li><li>CA_Ar (nombre)</li><li>Categorie (texte)</li><li>Quartier (texte)</li><li>Produit (texte)</li><li>Quantite (nombre)</li><li>Prix_Unitaire_Ar (nombre)</li></ul></div>""", unsafe_allow_html=True)

        if st.button("Charger les donnees COSMOS", width='stretch'):
            try:
                df = pd.read_excel('Code/Ventes_COSMOS_Complet.xlsx')
                st.session_state.df = df
                st.session_state.df_clean = None
                st.success(f"Donnees COSMOS chargees ! {len(df)} lignes, {len(df.columns)} colonnes")
                st.rerun()
            except Exception as e:
                st.error(f"Impossible de charger les donnees par defaut. Erreur : {e}")
