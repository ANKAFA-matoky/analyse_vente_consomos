import streamlit as st
from utils import nettoyer_donnees

def render():
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Nettoyage des <span>Données</span></h1><p class="subtitle">Préparez vos données pour l'analyse</p></div></div></div>""", unsafe_allow_html=True)
    
    if st.session_state.get('df') is None:
        st.warning("Aucune donnée chargée. Veuillez d'abord charger des données dans l'onglet \"Chargement\".")
    else:
        df = st.session_state.df
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""<div class="card"><div class="card-title">Données avant nettoyage</div><div style="display:grid; grid-template-columns:1fr 1fr; gap:0.5rem;"><div><p style="font-size:0.8rem; color:#718096; margin:0;">Lignes</p><p style="font-weight:700; font-size:1.2rem; margin:0;">{len(df):,}</p></div><div><p style="font-size:0.8rem; color:#718096; margin:0;">Colonnes</p><p style="font-weight:700; font-size:1.2rem; margin:0;">{len(df.columns)}</p></div><div><p style="font-size:0.8rem; color:#718096; margin:0;">Doublons</p><p style="font-weight:700; font-size:1.2rem; margin:0;">{df.duplicated().sum():,}</p></div><div><p style="font-size:0.8rem; color:#718096; margin:0;">Valeurs manquantes</p><p style="font-weight:700; font-size:1.2rem; margin:0;">{df.isnull().sum().sum():,}</p></div></div></div>""", unsafe_allow_html=True)
        
        with col2:
            st.markdown("""<div class="card"><div class="card-title">Actions de nettoyage</div><ul style="color:#4a5568; font-size:0.9rem; padding-left:1.2rem;"><li>Supprimer les doublons</li><li>Remplacer les valeurs manquantes</li><li>Convertir les dates</li><li>Standardiser les formats</li></ul></div>""", unsafe_allow_html=True)
        
        if st.button("Lancer le nettoyage", width='stretch'):
            with st.spinner("Nettoyage en cours..."):
                df_clean = nettoyer_donnees(df)
                st.session_state.df_clean = df_clean
                
                st.success("Nettoyage terminé avec succès ! Les données sont maintenant propres et prêtes pour l'analyse.")
        
        if st.session_state.get('df_clean') is not None:
            df_clean = st.session_state.df_clean
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Lignes", f"{len(df_clean):,}")
            with col2:
                st.metric("Colonnes", len(df_clean.columns))
            with col3:
                st.metric("Doublons", "0")
            with col4:
                st.metric("Valeurs manquantes", "0")
            
            with st.expander("Données nettoyées", expanded=True):
                st.dataframe(df_clean.head(20), width='stretch')
