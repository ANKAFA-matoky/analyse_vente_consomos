import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error, accuracy_score

def render():
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Creation du <span>Modele</span></h1><p class="subtitle">Entrainez un modele predictif</p></div></div></div>""", unsafe_allow_html=True)
    
    df = st.session_state.get('df_clean')
    if df is None:
        df = st.session_state.get('df')
    
    if df is None:
        st.markdown("""
<div class="warning-box">
    <b>Aucune donnée chargée</b><br>
    Veuillez d'abord charger et nettoyer des données.
</div>
""", unsafe_allow_html=True)
    else:
        num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        if len(num_cols) < 2:
            st.markdown("""
<div class="warning-box">
    <b>Données insuffisantes</b><br>
    Besoin d'au moins 2 colonnes numériques.
</div>
""", unsafe_allow_html=True)
        else:
            col1, col2 = st.columns(2)
            
            with col1:
                target = st.selectbox(" Variable à prédire (Y)", num_cols)
            
            with col2:
                features_options = [c for c in num_cols if c != target]
                default_features = features_options[:2] if len(features_options) >= 2 else features_options
                features = st.multiselect(
                    " Variables d'entrée (X)",
                    features_options,
                    default=default_features
                )
            
            if features and target:
                type_modele = st.radio(
                    "Type de modèle",
                    [" Régression (prédire un nombre)", 
                     " Classification (Oui/Non)"],
                    horizontal=True
                )
                
                if st.button(" Entraîner le modèle", width='stretch'):
                    with st.spinner("Entraînement en cours..."):
                        X = df[features]
                        y = df[target]
                        
                        X_train, X_test, y_train, y_test = train_test_split(
                            X, y, test_size=0.3, random_state=42
                        )
                        
                        if "Régression" in type_modele:
                            modele = LinearRegression()
                            modele.fit(X_train, y_train)
                            y_pred = modele.predict(X_test)
                            
                            r2 = r2_score(y_test, y_pred)
                            rmse = np.sqrt(mean_squared_error(y_test, y_pred))
                            mae = mean_absolute_error(y_test, y_pred)
                            
                            st.markdown("""
<div class="success-box">
    <b>Modèle entraîné avec succès !</b>
</div>
""", unsafe_allow_html=True)
                            
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.metric(" R²", f"{r2:.4f}")
                            with col2:
                                st.metric(" RMSE", f"{rmse:,.0f}")
                            with col3:
                                st.metric(" MAE", f"{mae:,.0f}")
                            
                            st.session_state.modele = modele
                            st.session_state.features = features
                            st.session_state.target = target
                            st.session_state.modele_type = "Régression"
                            
                            # Graphique
                            fig = px.scatter(x=y_test, y=y_pred, 
                                            title="Prédictions vs Réalité",
                                            labels={'x': 'Valeurs réelles', 'y': 'Prédictions'})
                            fig.add_trace(go.Scatter(x=[y_test.min(), y_test.max()], 
                                                     y=[y_test.min(), y_test.max()],
                                                     mode='lines', name='Prédiction parfaite'))
                            st.plotly_chart(fig, width='stretch')
                        
                        elif "Classification" in type_modele:
                            y_class = (y > y.median()).astype(int)
                            X_train, X_test, y_train_c, y_test_c = train_test_split(
                                X, y_class, test_size=0.3, random_state=42
                            )
                            
                            modele = DecisionTreeClassifier(max_depth=5, random_state=42)
                            modele.fit(X_train, y_train_c)
                            y_pred = modele.predict(X_test)
                            
                            acc = accuracy_score(y_test_c, y_pred)
                            
                            st.markdown("""
<div class="success-box">
    <b>Modèle entraîné avec succès !</b>
</div>
""", unsafe_allow_html=True)
                            
                            st.metric(" Précision", f"{acc*100:.1f}%")
                            
                            st.session_state.modele = modele
                            st.session_state.features = features
                            st.session_state.target = target
                            st.session_state.modele_type = "Classification"
