import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

print("=" * 80)
print(" MODÉLISATION DES DONNÉES - COSMOS ANTANANARIVO")
print("=" * 80)

# 1. CHARGEMENT ET PRÉPARATION DES DONNÉES
fichier = 'Ventes_COSMOS_Antananarivo.xlsx'
df_ventes = pd.read_excel(fichier, sheet_name='Ventes_COSMOS')

# Nettoyage des noms de colonnes
df_ventes.columns = df_ventes.columns.str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8')
df_ventes.rename(columns={'Categorie': 'Categorie', 'Quantite': 'Quantite'}, inplace=True)

print("\n1. PRÉPARATION DES DONNÉES")
print("-" * 60)

# Variables d'entrée (X) et de sortie (y) pour la prédiction du CA
# On prédit le CA à partir du Prix, de la Quantité et de la Remise
X = df_ventes[['Prix_Unitaire_Ar', 'Quantite', 'Remise_%']]
y = df_ventes['CA_Ar']

# Division des données : 70% pour l'entraînement, 30% pour le test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

print(f"Données totales : {len(df_ventes)} lignes")
print(f"Données d'entraînement (70%) : {len(X_train)} lignes")
print(f"Données de test (30%) : {len(X_test)} lignes")


# Fonction d'évaluation
def evaluer_modele(nom_modele, modele, X_test, y_test):
    predictions = modele.predict(X_test)
    r2 = r2_score(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    mae = mean_absolute_error(y_test, predictions)
    
    print(f"\n--- {nom_modele} ---")
    print(f"R² (Précision) : {r2:.4f} ({r2*100:.1f}%)")
    print(f"RMSE (Erreur Moyenne) : {rmse:,.2f} Ar")
    print(f"MAE (Erreur Absolue Moyenne) : {mae:,.2f} Ar")
    return r2


print("\n2. ENTRAÎNEMENT ET ÉVALUATION DES MODÈLES DE RÉGRESSION")
print("-" * 60)

# A. Régression Linéaire
modele_lr = LinearRegression()
modele_lr.fit(X_train, y_train)
evaluer_modele("Régression Linéaire", modele_lr, X_test, y_test)

# B. Arbre de Décision
modele_dt = DecisionTreeRegressor(random_state=42, max_depth=5)
modele_dt.fit(X_train, y_train)
evaluer_modele("Arbre de Décision", modele_dt, X_test, y_test)

# C. Forêt Aléatoire (Random Forest)
modele_rf = RandomForestRegressor(n_estimators=100, random_state=42)
modele_rf.fit(X_train, y_train)
evaluer_modele("Forêt Aléatoire (Random Forest)", modele_rf, X_test, y_test)


print("\n3. CLUSTERING (K-MEANS) - SEGMENTATION DES CLIENTS")
print("-" * 60)

# Préparation des données pour le clustering
# On regroupe par client pour analyser leurs habitudes
df_clients = df_ventes.groupby('Nom_Client').agg(
    Nb_Achats=('ID_Vente', 'count'),
    Total_Depense=('CA_Ar', 'sum')
).reset_index()

# K-Means avec 3 clusters (comme dans l'explication)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
X_clustering = df_clients[['Nb_Achats', 'Total_Depense']]
df_clients['Cluster'] = kmeans.fit_predict(X_clustering)

# Analyse des clusters
print("\nProfils des Segments Clients :")
for cluster in range(3):
    segment = df_clients[df_clients['Cluster'] == cluster]
    print(f"\nGroupe {cluster + 1} ({len(segment)} clients) :")
    print(f"- Achats moyens : {segment['Nb_Achats'].mean():.1f}")
    print(f"- Dépense moyenne : {segment['Total_Depense'].mean():,.2f} Ar")

# Visualisation simple du Clustering
plt.figure(figsize=(10, 6))
colors = ['blue', 'red', 'green']
for cluster in range(3):
    segment = df_clients[df_clients['Cluster'] == cluster]
    plt.scatter(segment['Nb_Achats'], segment['Total_Depense'], 
                c=colors[cluster], label=f'Groupe {cluster + 1}', alpha=0.7, s=100)

plt.title('Segmentation des Clients (K-Means)')
plt.xlabel('Nombre d\'achats')
plt.ylabel('Montant dépensé (Ar)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('Segmentation_Clients.png', dpi=300)
print("\nGraphique de segmentation sauvegardé sous 'Segmentation_Clients.png'")

print("\n" + "=" * 80)
print("MODÉLISATION TERMINÉE AVEC SUCCÈS")
print("=" * 80)
