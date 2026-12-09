# =============================================
# ANALYSE DES DONNEES - SANS SEABORN
# =============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=" * 80)
print(" ANALYSE DES DONNEES - COSMOS ANTANANARIVO")
print("=" * 80)

# 1. CHARGEMENT DES DONNEES
fichier = 'Ventes_COSMOS_Antananarivo.xlsx'
df_ventes = pd.read_excel(fichier, sheet_name='Ventes_COSMOS')
df_ventes.rename(columns={'Catégorie': 'Categorie', 'Quantité': 'Quantite'}, inplace=True)
df_ventes['Annee'] = pd.to_datetime(df_ventes['Date_Vente'], dayfirst=True).dt.year
df_ventes['Mois'] = pd.to_datetime(df_ventes['Date_Vente'], dayfirst=True).dt.month
df_produits = pd.read_excel(fichier, sheet_name='Produits_COSMOS')
df_clients = pd.read_excel(fichier, sheet_name='Clients_COSMOS')

print("\n DONNEES CHARGEES")
print("-" * 60)
print(f"Ventes : {len(df_ventes)} lignes")
print(f"Produits : {len(df_produits)} lignes")
print(f"Clients : {len(df_clients)} lignes")

# 2. STATISTIQUES GENERALES
print("\n1. STATISTIQUES GENERALES")
print("-" * 60)

ca_total = df_ventes['CA_Ar'].sum()
nb_ventes = len(df_ventes)
panier_moyen = ca_total / nb_ventes

print(f"CA Total : {ca_total:,.2f} Ar")
print(f"Nombre de ventes : {nb_ventes}")
print(f"Panier moyen : {panier_moyen:,.2f} Ar")
print(f"Clients uniques : {df_ventes['Nom_Client'].nunique()}")
print(f"Produits uniques : {df_ventes['Produit'].nunique()}")
print(f"Quartiers actifs : {df_ventes['Quartier'].nunique()}")

# 3. ANALYSE PAR CATEGORIE
print("\n2. ANALYSE PAR CATEGORIE")
print("-" * 60)

ca_categorie = df_ventes.groupby('Categorie')['CA_Ar'].agg(['sum', 'mean', 'count'])
ca_categorie.columns = ['CA_Total', 'CA_Moyen', 'Nb_Ventes']
ca_categorie['%_CA'] = (ca_categorie['CA_Total'] / ca_categorie['CA_Total'].sum() * 100).round(2)
ca_categorie = ca_categorie.sort_values('CA_Total', ascending=False)
print(ca_categorie)

# Graphique CA par categorie (camembert)
plt.figure(figsize=(8, 8))
plt.pie(ca_categorie['CA_Total'], labels=ca_categorie.index, autopct='%1.1f%%', startangle=90)
plt.title('Repartition du CA par Categorie')
plt.savefig('CA_par_Categorie.png', dpi=300, bbox_inches='tight')
plt.show()

# 4. TOP 5 PRODUITS PAR CA
print("\n3. TOP 5 PRODUITS PAR CA")
print("-" * 60)

top_produits = df_ventes.groupby('Produit')['CA_Ar'].sum().sort_values(ascending=False).head(5)
for i, (produit, ca) in enumerate(top_produits.items(), 1):
    print(f"{i}. {produit} : {ca:,.2f} Ar")

# Graphique Top 5 produits (barres horizontales)
plt.figure(figsize=(10, 6))
plt.barh(top_produits.index, top_produits.values, color='teal')
plt.title('Top 5 Produits par CA')
plt.xlabel('CA (Ar)')
plt.tight_layout()
plt.savefig('Top_5_Produits.png', dpi=300, bbox_inches='tight')
plt.show()

# 5. TOP 5 PRODUITS PAR QUANTITE
print("\n4. TOP 5 PRODUITS PAR QUANTITE VENDUE")
print("-" * 60)

top_quantite = df_ventes.groupby('Produit')['Quantite'].sum().sort_values(ascending=False).head(5)
for i, (produit, qte) in enumerate(top_quantite.items(), 1):
    print(f"{i}. {produit} : {qte} unites")

# 6. ANALYSE TEMPORELLE
print("\n5. ANALYSE TEMPORELLE")
print("-" * 60)

# CA par annee
ca_annee = df_ventes.groupby('Annee')['CA_Ar'].sum()
print("CA par annee :")
for annee, ca in ca_annee.items():
    print(f"  {annee} : {ca:,.2f} Ar")

# CA par mois
ca_mois = df_ventes.groupby('Mois')['CA_Ar'].sum()
print("\nCA par mois :")
for mois, ca in ca_mois.items():
    print(f"  Mois {mois:02d} : {ca:,.2f} Ar")

# Graphique CA par mois
plt.figure(figsize=(12, 6))
plt.bar(ca_mois.index, ca_mois.values, color='steelblue')
plt.title('CA par Mois')
plt.xlabel('Mois')
plt.ylabel('CA (Ar)')
plt.xticks(range(1, 13))
plt.savefig('CA_par_Mois.png', dpi=300, bbox_inches='tight')
plt.show()

# 7. TOP 5 QUARTIERS PAR CA
print("\n6. TOP 5 QUARTIERS PAR CA")
print("-" * 60)

ca_quartier = df_ventes.groupby('Quartier')['CA_Ar'].sum().sort_values(ascending=False).head(5)
for i, (quartier, ca) in enumerate(ca_quartier.items(), 1):
    print(f"{i}. {quartier} : {ca:,.2f} Ar")

# Graphique Top 5 quartiers
plt.figure(figsize=(10, 6))
plt.bar(ca_quartier.index, ca_quartier.values, color='purple', alpha=0.7)
plt.title('Top 5 Quartiers par CA')
plt.xlabel('Quartier')
plt.ylabel('CA (Ar)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('Top_5_Quartiers.png', dpi=300, bbox_inches='tight')
plt.show()

# 8. ANALYSE DES MOYENS DE PAIEMENT
print("\n7. ANALYSE DES MOYENS DE PAIEMENT")
print("-" * 60)

paiements = df_ventes['Moyen_Paiement'].value_counts()
for paiement, nb in paiements.items():
    pct = (nb / len(df_ventes)) * 100
    print(f"  {paiement} : {nb} transactions ({pct:.1f}%)")

# Graphique des paiements
plt.figure(figsize=(8, 8))
plt.pie(paiements.values, labels=paiements.index, autopct='%1.1f%%', startangle=90)
plt.title('Repartition des Moyens de Paiement')
plt.savefig('Moyens_Paiement.png', dpi=300, bbox_inches='tight')
plt.show()

# 9. ANALYSE DES REMISES
print("\n8. ANALYSE DES REMISES")
print("-" * 60)

print(f"Remise moyenne : {df_ventes['Remise_%'].mean():.1f}%")
print(f"Remise mediane : {df_ventes['Remise_%'].median():.1f}%")
print(f"Remise minimum : {df_ventes['Remise_%'].min():.1f}%")
print(f"Remise maximum : {df_ventes['Remise_%'].max():.1f}%")

# 10. RESUME
print("\n" + "=" * 80)
print(" RESUME DE L'ANALYSE")
print("=" * 80)
print(f"CA Total : {ca_total:,.2f} Ar")
print(f"Meilleure categorie : {ca_categorie.index[0]} ({ca_categorie.iloc[0]['%_CA']}%)")
print(f"Meilleur produit : {top_produits.index[0]}")
print(f"Produit le plus vendu : {top_quantite.index[0]}")
print(f"Meilleur quartier : {ca_quartier.index[0]}")
print(f"Meilleur mois : {ca_mois.idxmax()}")
print(f"Paiement principal : {paiements.index[0]}")
print("=" * 80)
print(" ANALYSE TERMINEE AVEC SUCCES")
print("=" * 80)
