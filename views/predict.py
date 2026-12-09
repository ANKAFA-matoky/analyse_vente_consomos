import streamlit as st
import pandas as pd
from utils import detecter_colonnes, generer_recommandations_ia

def render():
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Prediction</h1><p class="subtitle">Faites des predictions avec votre modele</p></div></div></div>""", unsafe_allow_html=True)

    if st.session_state.get('modele') is None:
        st.warning("Aucun modele entraine. Veuillez d'abord creer un modele dans l'onglet Modele.")
    else:
        features = st.session_state.features
        target = st.session_state.target

        st.info(f"Modele : {st.session_state.modele_type} | Variable a predire : {target}")

        df = st.session_state.get('df_clean')
        if df is None:
            df = st.session_state.get('df')

        col_left, col_right = st.columns([2, 1])

        with col_left:
            st.subheader("Entrez les valeurs")
            cols = st.columns(min(len(features), 4))
            valeurs = {}

            for i, feat in enumerate(features):
                with cols[i % len(cols)]:
                    min_val = float(df[feat].min())
                    max_val = float(df[feat].max())
                    valeurs[feat] = st.number_input(
                        f"{feat}",
                        min_value=min_val,
                        max_value=max_val,
                        value=(min_val + max_val) / 2,
                        format="%.0f"
                    )

        with col_right:
            st.subheader("Prompt IA personnalise")
            prompt_predict = st.text_area(
                "Orientation de la recommandation :",
                value="",
                placeholder="Ex: Besoin augmentation prix\nAlerte stock machine\nPrevision ventes...",
                height=120
            )

        if st.button("Predire et analyser", width='stretch'):
            with st.spinner("Prediction en cours..."):
                X_new = pd.DataFrame([valeurs])
                prediction = st.session_state.modele.predict(X_new)
                pred_val = prediction[0]

                st.success(f"Prediction effectuee avec succes !")
                st.metric(f"{target} predit", f"{pred_val:,.2f}")

                # Valeurs saisies
                with st.expander("Valeurs utilisees pour la prediction", expanded=False):
                    for feat, val in valeurs.items():
                        st.write(f"**{feat}** : {val:,.0f}")

                # --- Recommandations IA apres prediction ---
                st.markdown("---")
                st.subheader("Recommandations & Decisions Strategiques")
                st.caption("Conseils generes automatiquement en fonction de la prediction et de votre orientation.")

                reccs = generer_recommandations_ia(
                    df,
                    custom_prompt=prompt_predict,
                    prediction_val=pred_val,
                    target_col=target
                )

                for i, rec in enumerate(reccs, 1):
                    st.info(f"**Conseil {i}** : {rec}")

