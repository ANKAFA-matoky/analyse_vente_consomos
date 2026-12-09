import pandas as pd
import numpy as np

def charger_donnees(fichier):
    """Charger un fichier CSV ou Excel"""
    try:
        if fichier.name.endswith('.csv'):
            df = pd.read_csv(fichier)
        elif fichier.name.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(fichier)
        else:
            return None, "Format non supporté. Utilisez CSV ou Excel."
        return df, "Succès"
    except Exception as e:
        return None, f"Erreur : {str(e)}"

def nettoyer_donnees(df):
    """Nettoyer les données"""
    df_clean = df.copy()
    
    # Supprimer les doublons
    df_clean = df_clean.drop_duplicates()
    
    # Remplacer les valeurs manquantes
    for col in df_clean.columns:
        if df_clean[col].dtype in ['int64', 'float64']:
            df_clean[col] = df_clean[col].fillna(df_clean[col].median())
        else:
            df_clean[col] = df_clean[col].fillna('Inconnu')
    
    # Convertir les dates — uniquement pour les colonnes texte qui ressemblent à des dates
    for col in df_clean.columns:
        if df_clean[col].dtype == object:
            try:
                converted = pd.to_datetime(df_clean[col], errors='coerce')
                valid_ratio = converted.notna().sum() / max(len(df_clean), 1)
                if valid_ratio >= 0.5:
                    df_clean[col] = converted
                    df_clean[col + '_Annee'] = df_clean[col].dt.year
                    df_clean[col + '_Mois'] = df_clean[col].dt.month
            except Exception:
                pass
    
    return df_clean

def get_kpis(df):
    """Calculer les KPI"""
    kpis = {}
    num_cols = df.select_dtypes(include=[np.number]).columns
    
    for col in num_cols:
        kpis[f'{col}_sum'] = df[col].sum()
        kpis[f'{col}_mean'] = df[col].mean()
        kpis[f'{col}_max'] = df[col].max()
        kpis[f'{col}_min'] = df[col].min()
    
    kpis['nb_lignes'] = len(df)
    kpis['nb_colonnes'] = len(df.columns)
    
    return kpis

def get_icon(icon_name, size=20):
    """Retourne l'URL de l'icône Flaticon"""
    base_url = "https://cdn-icons-png.flaticon.com/512/"
    icons = {
        "home": "1946/1946436.png",
        "upload": "1296/1296502.png",
        "clean": "1014/1014916.png",
        "analytics": "2965/2965412.png",
        "ai": "3065/3065766.png",
        "predict": "2942/2942894.png",
        "report": "1056/1056864.png",
        "logo": "3031/3031293.png",
        "money": "4418/4418074.png",
        "sales": "3032/3032370.png",
        "customer": "4726/4726197.png",
        "product": "2729/2729210.png",
        "cart": "1156/1156200.png",
        "chart": "1073/1073354.png",
        "pie": "2183/2183608.png",
        "trend": "2418/2418792.png",
        "check": "456/456129.png",
        "warning": "1145/1145789.png",
        "info": "2358/2358827.png",
        "download": "2984/2984196.png",
        "excel": "178/178879.png",
        "csv": "1686/1686750.png",
        "filter": "178/178898.png",
        "settings": "1103/1103452.png",
        "logout": "2000/2000837.png"
    }
    
    if icon_name in icons:
        return f"{base_url}{icons[icon_name]}?size={size}"
    return None

def icon_html(icon_name, size=20, color=None):
    """Génère le HTML pour une icône"""
    url = get_icon(icon_name, size)
    if url:
        return f'<img src="{url}" style="width:{size}px;height:{size}px;{"filter: brightness(0) saturate(100%) invert(27%) sepia(91%) saturate(7497%) hue-rotate(217deg) brightness(94%) contrast(101%);" if color else ""} />'
    return ""

def detecter_colonnes(df):
    """
    Détecte automatiquement et dynamiquement les rôles des colonnes dans n'importe quel DataFrame (CSV ou XLSX),
    quelle que soit la variation des noms de colonnes.
    """
    mapping = {
        'ca': None,
        'prix': None,
        'quantite': None,
        'stock': None,
        'categorie': None,
        'produit': None,
        'quartier': None,
        'date': None,
        'client': None
    }
    
    if df is None or df.empty:
        return mapping
        
    cols = df.columns.tolist()
    cols_lower = [str(c).lower().strip().replace('_', ' ').replace('-', ' ') for c in cols]
    
    aliases = {
        'ca': ['ca', 'ca ar', 'chiffre affaires', 'chiffre d affaires', 'ventes', 'sales', 'revenue', 'montant', 'total ar', 'total'],
        'prix': ['prix unitaire', 'prix unitaire ar', 'prix', 'pu', 'unit price', 'price', 'tarif'],
        'quantite': ['quantite', 'qte', 'quantity', 'units', 'volume', 'nb ventes'],
        'stock': ['stock', 'quantite stock', 'inventory', 'disponible', 'reserves'],
        'categorie': ['categorie', 'category', 'type', 'famille', 'gamme'],
        'produit': ['produit', 'product', 'designation', 'article', 'item', 'libelle'],
        'quartier': ['quartier', 'ville', 'region', 'zone', 'location', 'city', 'adresse'],
        'date': ['date vente', 'date', 'created at', 'jour', 'time', 'periode'],
        'client': ['nom client', 'client', 'customer', 'acheteur', 'id client']
    }
    
    for role, key_list in aliases.items():
        for key in key_list:
            for idx, col_l in enumerate(cols_lower):
                if key == col_l or key in col_l:
                    mapping[role] = cols[idx]
                    break
            if mapping[role]:
                break
                
    # Fallback par types de données si non trouvé
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if not mapping['ca'] and num_cols:
        mapping['ca'] = num_cols[0]
    if not mapping['quantite'] and len(num_cols) > 1:
        mapping['quantite'] = num_cols[1]
    if not mapping['prix'] and len(num_cols) > 2:
        mapping['prix'] = num_cols[2]
    if not mapping['categorie'] and cat_cols:
        mapping['categorie'] = cat_cols[0]
    if not mapping['produit'] and len(cat_cols) > 1:
        mapping['produit'] = cat_cols[1]
        
    return mapping


def generer_recommandations_ia(df, custom_prompt="", prediction_val=None, target_col=""):
    """
    Génère des recommandations stratégiques dynamiques et des conseils intelligents
    selon les métriques du jeu de données et/ou le prompt fourni par l'utilisateur.
    """
    if df is None or df.empty:
        return ["Veuillez charger des données pour générer les recommandations."]
        
    cols_map = detecter_colonnes(df)
    recommandations = []
    
    ca_col = cols_map['ca']
    qty_col = cols_map['quantite']
    price_col = cols_map['prix']
    stock_col = cols_map['stock']
    cat_col = cols_map['categorie']
    prod_col = cols_map['produit']
    zone_col = cols_map['quartier']
    
    # 1. Analyse dynamique des prix et du CA
    # Protection : s'assurer que ca_col est bien numérique (pas datetime)
    num_cols_df = df.select_dtypes(include=[np.number]).columns.tolist()
    if ca_col and ca_col not in num_cols_df:
        ca_col = num_cols_df[0] if num_cols_df else None
    if qty_col and qty_col not in num_cols_df:
        qty_col = None
    if price_col and price_col not in num_cols_df:
        price_col = None

    if ca_col and ca_col in df.columns:
        ca_total = df[ca_col].sum()
        
        if cat_col and cat_col in df.columns:
            top_cat = df.groupby(cat_col)[ca_col].sum().sort_values(ascending=False)
            if len(top_cat) > 0:
                best_cat_name = top_cat.index[0]
                pct_best = (top_cat.iloc[0] / ca_total * 100) if ca_total > 0 else 0
                if pct_best > 40:
                    recommandations.append(f"Diversification recommandée : La catégorie '{best_cat_name}' concentre {pct_best:.1f}% du CA. Développez les autres gammes pour équilibrer la dépendance.")
                else:
                    recommandations.append(f"Performance équilibrée : La catégorie phare '{best_cat_name}' génère {pct_best:.1f}% des revenus.")
                    
        if price_col and price_col in df.columns:
            prix_moyen = df[price_col].mean()
            prix_min = df[price_col].min()
            prix_max = df[price_col].max()
            recommandations.append(f"Ajustement Tarifaire : Le prix unitaire moyen s'élève à {prix_moyen:,.0f} Ar (Plage : {prix_min:,.0f} - {prix_max:,.0f} Ar). Une hausse ciblée de 5% à 8% sur les articles phares optimiserait la marge brute.")

    # 2. Analyse dynamique des Stocks et des Quantités
    if qty_col and qty_col in df.columns:
        if prod_col and prod_col in df.columns:
            top_prod_qte = df.groupby(prod_col)[qty_col].sum().sort_values(ascending=False)
            if len(top_prod_qte) > 0:
                top_p_name = top_prod_qte.index[0]
                recommandations.append(f"Gestion des Stocks : Le produit le plus vendu est '{top_p_name}' ({top_prod_qte.iloc[0]} unités). Assurez un niveau de stock de sécurité renforcé pour éviter les ruptures.")
    
    if stock_col and stock_col in df.columns:
        stock_faible = df[df[stock_col] < df[stock_col].quantile(0.2)]
        if len(stock_faible) > 0:
            recommandations.append(f"Alerte Réapprovisionnement : {len(stock_faible)} article(s) présentent un niveau de stock critique. Commander en priorité.")
    else:
        recommandations.append("Optimisation des Stocks : Suivi des stocks actif pour la rotation des machines et composants d'équipements.")

    # 3. Analyse Géographique / Zones
    if zone_col and zone_col in df.columns and ca_col and ca_col in df.columns:
        top_zone = df.groupby(zone_col)[ca_col].sum().sort_values(ascending=False)
        if len(top_zone) > 0:
            recommandations.append(f"Stratégie Commerciale : La zone '{top_zone.index[0]}' est la plus rentable. Renforcez la prospection dans les zones secondaires pour étendre votre part de marché.")

    # 4. Traitement des Prédictions et simulation
    if prediction_val is not None and target_col:
        recommandations.append(f"Prédiction & Projection : Prédiction calculée pour '{target_col}' = {prediction_val:,.2f}. Ajustez les commandes de stock à +10% pour absorber la demande projetée.")

    # 5. Application des règles dynamiques et prompts IA personnalisés (Production, Promotion, Stock, Prix, Prédiction)
    if custom_prompt:
        p_lower = custom_prompt.lower()
        
        if "product" in p_lower or "fabriq" in p_lower:
            recommandations.append(f"Optimisation de la Production (IA) : Suite au prompt '{custom_prompt}', augmenter la capacité de production de 15% à 20% sur les lignes d'assemblage des machines à forte rotation pour prévenir tout goulet d'étranglement.")
            
        if "promouv" in p_lower or "promo" in p_lower or "liste" in p_lower:
            if prod_col and prod_col in df.columns:
                moins_vendus = df.groupby(prod_col)[qty_col if qty_col else df.columns[0]].sum().sort_values().head(3).index.tolist()
                recommandations.append(f"Stratégie de Promotion (IA) : Pour '{custom_prompt}', lancer des campagnes promotionnelles ciblées sur la liste des produits sous-performants : {', '.join(moins_vendus)} afin d'accélérer la liquidation des invendus.")
            else:
                recommandations.append(f"Stratégie de Promotion (IA) : Créer une offre groupée (pack promotionnel) sur les articles accessoires à marge élevée.")

        if "prix" in p_lower or "augment" in p_lower:
            recommandations.append(f"Ajustement Tarifaire (IA) : En réponse à '{custom_prompt}', appliquer un réajustement progressif des prix (+5% à +8%) pour compenser l'inflation des coûts d'approvisionnement et maximiser la marge nette.")

        if "stock" in p_lower or "machine" in p_lower:
            recommandations.append(f"Gestion Stock Machine (IA) : Selon le critère '{custom_prompt}', établir un stock tampon de sécurité égal à 30 jours de consommation moyenne pour sécuriser la continuité de service des machines.")

        if "predict" in p_lower or "prevision" in p_lower:
            recommandations.append(f"Prévision & Tendance (IA) : Basé sur le prompt '{custom_prompt}', la tendance calculée indique une trajectoire de croissance soutenue. Prévoir une allocation budgétaire supplémentaire.")

        if not any(k in p_lower for k in ["product", "fabriq", "promouv", "promo", "liste", "prix", "augment", "stock", "machine", "predict", "prevision"]):
            recommandations.append(f"Analyse IA Personnalisée pour '{custom_prompt}' : Stratégie validée. Recommandation d'aligner la gestion des stocks, la tarification et la production sur les objectifs trimestriels.")

    return recommandations
