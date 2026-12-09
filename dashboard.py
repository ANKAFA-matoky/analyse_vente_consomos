# =============================================
# APPLICATION COMPLETE COSMOS
# DATA SCIENCE - ANALYSE DES VENTES
# VERSION PRO - UX/UI DESIGN (PINTEREST INSPIRED)
# =============================================

import streamlit as st
import sys
import os

# Add the Code directory to path for imports
sys.path.append(os.path.dirname(__file__))

# Import views
from views import home, upload, clean, analyze, model, predict, report

# =============================================
# CONFIGURATION DE LA PAGE
# =============================================

st.set_page_config(
    page_title="COSMOS Data Science",
    page_icon="https://cdn-icons-png.flaticon.com/512/3031/3031293.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================
# STYLE CSS PERSONNALISÉ - DESIGN PINTEREST
# =============================================

st.markdown("""
<meta name="google" content="notranslate">
<link href="https://fonts.googleapis.com/icon?family=Material+Icons" rel="stylesheet">
<style>
    /* ===== STYLE GÉNÉRAL (Pinterest vibe) ===== */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
        
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: #333333;
    }
    
    .stMarkdown, .stText, p, h1, h2, h3, h4, h5, h6, li, span {
        color: #333333;
    }
    
    .stApp {
        background-color: #f9f9f9;
    }
    
    /* ===== SIDEBAR ===== */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: none;
        box-shadow: 4px 0 15px rgba(0, 0, 0, 0.03);
    }
    
    /* Styling the radio buttons in sidebar to look like clean navigation */
    div.stRadio > div {
        gap: 0.5rem;
    }
    
    div.stRadio > div > label {
        background-color: transparent;
        padding: 0.75rem 1rem;
        border-radius: 12px;
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    div.stRadio > div > label:hover {
        background-color: #f0f0f0;
    }
    
    div.stRadio > div > label[data-checked="true"] {
        background-color: #111111;
        color: white;
    }
    
    div.stRadio > div > label[data-checked="true"] p {
        color: white !important;
        font-weight: 600;
    }
    
    /* ===== HEADER ===== */
    .app-header {
        background-color: #ffffff;
        padding: 1.5rem 2rem;
        border-radius: 24px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        margin-bottom: 2rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        border: none;
    }
    
    .app-header .logo {
        display: flex;
        align-items: center;
        gap: 1.2rem;
    }
    
    .app-header .logo img {
        height: 48px;
        width: 48px;
        border-radius: 12px;
    }
    
    .app-header .logo h1 {
        font-size: 1.8rem;
        font-weight: 800;
        color: #111;
        margin: 0;
        letter-spacing: -0.5px;
    }
    
    .app-header .logo h1 span {
        color: #e60023; /* Pinterest Red */
    }
    
    .app-header .logo .subtitle {
        font-size: 0.85rem;
        color: #767676;
        margin: 0;
        font-weight: 500;
    }
    
    .app-header .header-right {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .app-header .header-right .badge {
        background-color: #f0f0f0;
        color: #111;
        padding: 0.4rem 1.2rem;
        border-radius: 30px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    /* ===== CARTES ===== */
    .card {
        background-color: #ffffff;
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        border: none;
        margin-bottom: 1.5rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 30px rgba(0,0,0,0.08);
    }
    
    .card-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #111;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    
    /* ===== KPI CARDS (Masonry/Pinterest feel) ===== */
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1.5rem;
        margin-bottom: 2rem;
    }
    
    .kpi-card {
        background-color: #ffffff;
        border-radius: 24px;
        padding: 1.5rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        border: none;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .kpi-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 12px 24px rgba(0,0,0,0.08);
    }
    
    .kpi-card .kpi-icon {
        width: 48px;
        height: 48px;
        margin: 0 auto 0.8rem;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 16px;
    }
    
    .kpi-card .kpi-value {
        font-size: 1.8rem;
        font-weight: 800;
        color: #111;
        letter-spacing: -0.5px;
    }
    
    .kpi-card .kpi-label {
        font-size: 0.85rem;
        color: #767676;
        margin-top: 0.3rem;
        font-weight: 500;
    }
    
    /* Colors */
    .kpi-blue .kpi-icon { background-color: #e8f0fe; }
    .kpi-green .kpi-icon { background-color: #e6f4ea; }
    .kpi-orange .kpi-icon { background-color: #fef7e0; }
    .kpi-purple .kpi-icon { background-color: #f3e8fd; }
    .kpi-red .kpi-icon { background-color: #fce8e6; }
    
    /* ===== UPLOAD ZONE ===== */
    .upload-zone {
        border: 2px dashed #ddd;
        border-radius: 24px;
        padding: 4rem 2rem;
        text-align: center;
        background-color: #fafafa;
        transition: all 0.3s ease;
    }
    
    .upload-zone:hover {
        border-color: #e60023;
        background-color: #fffafb;
    }
    
    /* ===== INFO, SUCCESS, WARNING ===== */
    .info-box, .success-box, .warning-box, .error-box {
        padding: 1.2rem 1.5rem;
        border-radius: 16px;
        margin: 1rem 0;
        font-weight: 500;
        border: none;
    }
    
    .info-box { background-color: #e8f0fe; color: #1967d2; }
    .success-box { background-color: #e6f4ea; color: #137333; }
    .warning-box { background-color: #fef7e0; color: #b06000; }
    .error-box { background-color: #fce8e6; color: #c5221f; }
    
    /* ===== FOOTER ===== */
    .app-footer {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 24px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        margin-top: 3rem;
        text-align: center;
    }
    
    .app-footer .footer-text {
        color: #767676;
        font-size: 0.9rem;
        font-weight: 500;
    }
    
    /* Button Styles override */
    .stButton > button {
        border-radius: 30px !important;
        font-weight: 600 !important;
        padding: 0.6rem 1.5rem !important;
        border: none !important;
        background-color: #f0f0f0 !important;
        color: #111 !important;
        transition: all 0.3s ease !important;
    }
    .stButton > button:hover {
        background-color: #e0e0e0 !important;
        transform: scale(1.02);
    }
    .stButton > button:active {
        background-color: #111 !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# =============================================
# INITIALISATION DE LA SESSION
# =============================================

if 'df' not in st.session_state:
    st.session_state.df = None
if 'df_clean' not in st.session_state:
    st.session_state.df_clean = None
if 'page' not in st.session_state:
    st.session_state.page = "Accueil"
if 'modele' not in st.session_state:
    st.session_state.modele = None

# =============================================
# BARRE LATERALE - NAVIGATION
# =============================================

with st.sidebar:
    # Logo
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0 2rem 0;">
        <div style="width: 72px; height: 72px; background-color: #e60023; border-radius: 20px; display: flex; align-items: center; justify-content: center; margin: 0 auto;">
            <span style="color: white; font-size: 2rem; font-weight: 800;">C</span>
        </div>
        <h2 style="margin: 1rem 0 0 0; color: #111; font-weight: 800;">COSMOS</h2>
        <p style="color: #767676; font-size: 0.85rem; font-weight: 500; margin: 0;">Data Science</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    pages_dict = {
        "Accueil": home,
        "Chargement": upload,
        "Nettoyage": clean,
        "Analyse": analyze,
        "Modèle": model,
        "Prédiction": predict,
        "Rapport": report
    }
    
    # Set radio to current session state page if valid
    current_index = list(pages_dict.keys()).index(st.session_state.page) if st.session_state.page in pages_dict else 0
    
    selected_page = st.radio(
        "Navigation",
        list(pages_dict.keys()),
        index=current_index,
        label_visibility="collapsed"
    )
    
    # Update session state based on radio selection (handles clicks)
    if selected_page != st.session_state.page:
        st.session_state.page = selected_page
        st.rerun()
    
    st.markdown("<br><hr style='border: none; border-top: 1px solid #eee; margin: 1.5rem 0;'><br>", unsafe_allow_html=True)
    
    # Informations
    if st.session_state.get('df') is not None:
        st.markdown(f"""
        <div style="background: #111; padding: 1rem; border-radius: 16px; text-align: center;">
            <p style="margin:0; font-size:0.9rem; color: white; font-weight: 600;">
                <span class="material-icons" style="vertical-align: middle;">check_circle</span> {len(st.session_state.df)} lignes chargées
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="background: #f0f0f0; padding: 1rem; border-radius: 16px; text-align: center;">
            <p style="margin:0; font-size:0.9rem; color: #111; font-weight: 500;">
                <span class="material-icons" style="vertical-align: middle;">folder</span> Aucune donnée
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="text-align: center; color: #767676; font-size: 0.75rem; padding: 2rem 0; font-weight: 500;">
        <p style="margin:0;">© 2026 COSMOS</p>
        <p style="margin:0;">Made with <span class="material-icons" style="font-size: 14px; vertical-align: middle; color: #e60023;">favorite</span> in Mada</p>
    </div>
    """, unsafe_allow_html=True)

# =============================================
# ROUTING VERS LES VUES
# =============================================

# Render the selected page
if selected_page in pages_dict:
    pages_dict[selected_page].render()

# =============================================
# PIED DE PAGE COMMUN
# =============================================

st.markdown("""
<div class="app-footer">
    <p class="footer-text">
        <strong style="color:#111;">COSMOS Data Science</strong> - Analyse des Ventes de Matériel Informatique
    </p>
</div>
""", unsafe_allow_html=True)
