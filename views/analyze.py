import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
from utils import detecter_colonnes, generer_recommandations_ia

def render():
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Analyse des <span>Donnees</span></h1><p class="subtitle">Visualisez et comprenez vos donnees</p></div></div></div>""", unsafe_allow_html=True)
    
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
        # Détection dynamique des colonnes
        cols_map = detecter_colonnes(df)
        # Sélection strictement numérique pour les KPI (exclure datetime)
        num_cols = df.select_dtypes(include=[np.number]).columns

        kpis = []
        if len(num_cols) > 0:
            # Priorité à la colonne CA détectée, MAIS seulement si elle est bien numérique
            ca_detected = cols_map['ca']
            if ca_detected and ca_detected in num_cols:
                col_name = ca_detected
            else:
                col_name = num_cols[0]

            total = df[col_name].sum()
            moyenne = df[col_name].mean()
            
            kpis.append({"label": f"Total ({col_name})", "value": f"{total:,.0f}", "delta": None})
            kpis.append({"label": "Enregistrements", "value": f"{len(df):,}", "delta": None})
            kpis.append({"label": f"Moyenne ({col_name})", "value": f"{moyenne:,.0f}", "delta": None})
            
        client_col = cols_map['client']
        if client_col and client_col in df.columns:
            kpis.append({"label": "Clients uniques", "value": f"{df[client_col].nunique():,}", "delta": None})
            
        prod_col = cols_map['produit']
        if prod_col and prod_col in df.columns:
            kpis.append({"label": "Produits", "value": f"{df[prod_col].nunique()}", "delta": None})
            
        if kpis:
            cols = st.columns(len(kpis))
            for i, kpi in enumerate(kpis):
                with cols[i]:
                    st.metric(label=kpi["label"], value=kpi["value"], delta=kpi["delta"])
        
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["Distribution", "Évolution", "Répartition", "Corrélation", "Recommandations IA & Règles"])
        
        with tab1:
            col1, col2 = st.columns(2)
            
            with col1:
                if len(num_cols) > 0:
                    num_col = st.selectbox("Colonne numérique", num_cols.tolist())
                    if num_col:
                        fig = px.histogram(df, x=num_col, title=f"Distribution de {num_col}")
                        fig.update_layout(height=400, showlegend=False)
                        st.plotly_chart(fig, width='stretch')
            
            with col2:
                cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
                if cat_cols:
                    cat_col = st.selectbox("Colonne catégorielle", cat_cols)
                    if cat_col:
                        data = df[cat_col].value_counts().reset_index()
                        data.columns = ['Valeur', 'Fréquence']
                        fig = px.bar(data, x='Valeur', y='Fréquence', title=f"Fréquence de {cat_col}")
                        fig.update_layout(height=400, showlegend=False)
                        st.plotly_chart(fig, width='stretch')
        
        with tab2:
            date_cols = []
            for col in df.columns:
                try:
                    pd.to_datetime(df[col], errors='coerce', format='mixed')
                    date_cols.append(col)
                except:
                    pass
            
            if date_cols and len(num_cols) > 0:
                date_col = st.selectbox("Colonne de date", date_cols)
                num_col_evo = st.selectbox("Colonne à évoluer", num_cols.tolist(), key="num_col_evo")
                
                if date_col and num_col_evo:
                    df_temp = df.copy()
                    df_temp['Date_temp'] = pd.to_datetime(df_temp[date_col], errors='coerce', format='mixed')
                    df_temp['Mois'] = df_temp['Date_temp'].dt.to_period('M').astype(str)
                    evo_data = df_temp.groupby('Mois')[num_col_evo].sum().reset_index()
                    
                    fig = px.line(evo_data, x='Mois', y=num_col_evo, markers=True, 
                                  title=f"Évolution de {num_col_evo} par mois")
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, width='stretch')
            else:
                st.info("Aucune colonne de date détectée")
        
        with tab3:
            cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            if cat_cols:
                cat_col_pie = st.selectbox("Colonne pour le camembert", cat_cols, key="cat_col_pie")
                if cat_col_pie:
                    data = df[cat_col_pie].value_counts().reset_index()
                    data.columns = ['Valeur', 'Count']
                    fig = px.pie(data, values='Count', names='Valeur', title=f"Répartition de {cat_col_pie}")
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, width='stretch')
            else:
                st.info("Aucune colonne catégorielle")
        
        with tab4:
            if len(num_cols) > 1:
                corr = df[num_cols].corr()
                fig = px.imshow(corr, text_auto=True, title="Matrice de corrélation")
                fig.update_layout(height=400)
                st.plotly_chart(fig, width='stretch')
            else:
                st.info("Besoin de plusieurs colonnes numériques")

        with tab5:
            st.subheader("Recommandations Stratégiques & Moteur de Règles IA")
            st.caption("Ajustez ou entrez des règles dynamiques (ex: 'Hausse de prix de 10%', 'Alerte stock machines', 'Prédiction') pour faire varier l'analyse.")
            
            prompt_custom = st.text_input("Règle dynamique / Prompt d'orientation IA :", value="", placeholder="Ex: Besoin augmentation prix, stock machine, prédiction...")
            
            reccs = generer_recommandations_ia(df, custom_prompt=prompt_custom)
            
            for i, rec in enumerate(reccs, 1):
                st.info(f"**Conseil {i}** : {rec}")
