import streamlit as st
import pandas as pd
import numpy as np
import io
from utils import detecter_colonnes, generer_recommandations_ia

def render():
    st.markdown("""<div class="app-header"><div class="logo"><img src="https://cdn-icons-png.flaticon.com/512/3031/3031293.png" /><div><h1>Rapport <span>Complet</span></h1><p class="subtitle">Resume de votre analyse</p></div></div></div>""", unsafe_allow_html=True)

    df = st.session_state.get('df_clean')
    if df is None:
        df = st.session_state.get('df')

    if df is None:
        st.warning("Aucune donnee chargee. Veuillez d'abord charger des donnees.")
    else:
        # --- Detection dynamique des colonnes ---
        cols_map = detecter_colonnes(df)
        num_cols = df.select_dtypes(include=[np.number]).columns

        # Badge de mapping colonnes
        with st.expander("Verification & Mapping des colonnes detectees (CSV / Excel)", expanded=False):
            st.caption("L'algorithme detecte automatiquement les roles des colonnes, quelle que soit leur denomination.")
            mapping_data = []
            role_labels = {
                'ca': 'Chiffre d\'Affaires / Ventes',
                'prix': 'Prix Unitaire',
                'quantite': 'Quantite / Volume',
                'stock': 'Stock / Inventaire',
                'categorie': 'Categorie / Gamme',
                'produit': 'Produit / Article',
                'quartier': 'Zone / Region / Quartier',
                'date': 'Date / Periode',
                'client': 'Client / Acheteur'
            }
            for role, col_name in cols_map.items():
                status = "Detectee" if col_name else "Non trouvee"
                icon = "✅" if col_name else "⚠️"
                mapping_data.append({
                    'Role metier': role_labels.get(role, role),
                    'Colonne detectee': col_name if col_name else "—",
                    'Statut': f"{icon} {status}"
                })
            st.dataframe(pd.DataFrame(mapping_data), width='stretch')

        st.markdown("---")

        # --- Statistiques generales ---
        st.markdown("""<div class="card"><div class="card-title">Statistiques generales</div></div>""", unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Lignes", f"{len(df):,}")
        with col2:
            st.metric("Colonnes", len(df.columns))
        with col3:
            st.metric("Valeurs uniques", f"{df.nunique().sum():,}")
        with col4:
            st.metric("Colonnes numeriques", len(num_cols))

        # --- Details des colonnes ---
        st.markdown("""<div class="card"><div class="card-title">Details des colonnes</div></div>""", unsafe_allow_html=True)

        col_info = pd.DataFrame({
            'Colonne': df.columns,
            'Type': df.dtypes.astype(str).values,
            'Valeurs uniques': df.nunique().values,
            'Valeurs manquantes': df.isnull().sum().values
        })
        st.dataframe(col_info, width='stretch')

        # --- Statistiques descriptives ---
        if len(num_cols) > 0:
            st.markdown("""<div class="card"><div class="card-title">Statistiques descriptives</div></div>""", unsafe_allow_html=True)
            st.dataframe(df[num_cols].describe(), width='stretch')

        st.markdown("---")

        # ========================================================
        # SECTION RECOMMANDATIONS IA / REGLES DYNAMIQUES
        # ========================================================
        st.markdown("""<div class="card"><div class="card-title">Recommandations & Decisions Strategiques (Moteur IA)</div></div>""", unsafe_allow_html=True)

        st.caption("Saisissez un prompt ou une regle pour orienter les recommandations generees automatiquement.")

        col_prompt, col_btn = st.columns([3, 1])
        with col_prompt:
            prompt_rapport = st.text_input(
                "Regle / Prompt IA :",
                value=st.session_state.get('rapport_prompt', ''),
                placeholder="Ex: augmenter prix, alerte stock machine, prevision, optimiser zones..."
            )
        with col_btn:
            st.write("")
            if st.button("Analyser", width='stretch'):
                st.session_state['rapport_prompt'] = prompt_rapport

        prompt_actif = st.session_state.get('rapport_prompt', prompt_rapport)
        reccs = generer_recommandations_ia(df, custom_prompt=prompt_actif)

        for i, rec in enumerate(reccs, 1):
            st.info(f"**Conseil {i}** : {rec}")

        # Templates de prompts rapides
        st.caption("Prompts rapides :")
        quick_cols = st.columns(5)
        quick_prompts = [
            ("Prix & Marge", "augmenter prix"),
            ("Stock Machine", "alerte stock machine"),
            ("Production", "augmenter production"),
            ("Promotions", "promouvoir liste produits invendus"),
            ("Prédictions", "prevision ventes et tendance"),
        ]
        for idx, (label, qp) in enumerate(quick_prompts):
            with quick_cols[idx]:
                if st.button(label, width='stretch', key=f"qp_{idx}"):
                    st.session_state['rapport_prompt'] = qp
                    st.rerun()


        st.markdown("---")

        # --- Export ---
        st.markdown("""<div class="card"><div class="card-title">Exporter le rapport</div></div>""", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Telecharger CSV",
                data=csv,
                file_name='rapport_donnees.csv',
                mime='text/csv',
                width='stretch'
            )

        with col2:
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Donnees', index=False)
                if len(num_cols) > 0:
                    df[num_cols].describe().to_excel(writer, sheet_name='Statistiques')
                # Onglet recommandations dans Excel
                if reccs:
                    recc_df = pd.DataFrame({'N°': range(1, len(reccs)+1), 'Recommandation': reccs})
                    recc_df.to_excel(writer, sheet_name='Recommandations_IA', index=False)
                # Onglet mapping colonnes
                pd.DataFrame(mapping_data).to_excel(writer, sheet_name='Mapping_Colonnes', index=False)
            excel_data = output.getvalue()
            st.download_button(
                label="Telecharger Excel (complet)",
                data=excel_data,
                file_name='rapport_donnees.xlsx',
                mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                width='stretch'
            )

        with col3:
            # Export des recommandations seules en CSV
            if reccs:
                recc_csv = pd.DataFrame({'N°': range(1, len(reccs)+1), 'Recommandation': reccs})
                st.download_button(
                    label="Exporter Recommandations",
                    data=recc_csv.to_csv(index=False).encode('utf-8'),
                    file_name='recommandations_ia.csv',
                    mime='text/csv',
                    width='stretch'
                )

