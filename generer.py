# =============================================
# COLLECTE DE DONNÉES COMPLÈTE - COSMOS
# VENTES DE MATÉRIEL INFORMATIQUE - ANTANANARIVO
# VERSION SANS PANDAS - OPENPYXL UNIQUEMENT
# =============================================

# =============================================
# 1. IMPORTATION DES BIBLIOTHÈQUES
# =============================================

import random
from datetime import datetime, timedelta
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

print("=" * 80)
print(" COLLECTE DE DONNÉES COMPLÈTE - COSMOS ANTANANARIVO")
print("=" * 80)

# =============================================
# 2. DÉFINITION DES PRODUITS (40 produits)
# =============================================

produits = {
    1: {'nom': 'PC Portable HP 15s', 'categorie': 'Ordinateur', 'sous_categorie': 'Portable', 'prix': 2500000, 'fournisseur': 'HP', 'stock': 45, 'garantie': 12},
    2: {'nom': 'PC Portable Dell Inspiron 15', 'categorie': 'Ordinateur', 'sous_categorie': 'Portable', 'prix': 3200000, 'fournisseur': 'Dell', 'stock': 30, 'garantie': 24},
    3: {'nom': 'PC Portable Lenovo ThinkPad E14', 'categorie': 'Ordinateur', 'sous_categorie': 'Portable', 'prix': 4800000, 'fournisseur': 'Lenovo', 'stock': 25, 'garantie': 36},
    4: {'nom': 'PC Fixe Dell OptiPlex 7000', 'categorie': 'Ordinateur', 'sous_categorie': 'Fixe', 'prix': 3800000, 'fournisseur': 'Dell', 'stock': 20, 'garantie': 36},
    5: {'nom': 'PC Fixe HP ProDesk 400', 'categorie': 'Ordinateur', 'sous_categorie': 'Fixe', 'prix': 2900000, 'fournisseur': 'HP', 'stock': 35, 'garantie': 24},
    6: {'nom': 'MacBook Air M1 2024', 'categorie': 'Ordinateur', 'sous_categorie': 'Portable', 'prix': 5500000, 'fournisseur': 'Apple', 'stock': 15, 'garantie': 12},
    7: {'nom': 'Écran Samsung 24" Full HD', 'categorie': 'Périphérique', 'sous_categorie': 'Écran', 'prix': 650000, 'fournisseur': 'Samsung', 'stock': 60, 'garantie': 24},
    8: {'nom': 'Écran Dell 27" 4K UHD', 'categorie': 'Périphérique', 'sous_categorie': 'Écran', 'prix': 850000, 'fournisseur': 'Dell', 'stock': 40, 'garantie': 36},
    9: {'nom': 'Écran AOC 22" LED', 'categorie': 'Périphérique', 'sous_categorie': 'Écran', 'prix': 450000, 'fournisseur': 'AOC', 'stock': 55, 'garantie': 24},
    10: {'nom': 'Clavier Logitech K120 USB', 'categorie': 'Périphérique', 'sous_categorie': 'Clavier', 'prix': 75000, 'fournisseur': 'Logitech', 'stock': 120, 'garantie': 12},
    11: {'nom': 'Clavier Mécanique Redragon', 'categorie': 'Périphérique', 'sous_categorie': 'Clavier', 'prix': 180000, 'fournisseur': 'Redragon', 'stock': 80, 'garantie': 24},
    12: {'nom': 'Clavier Sans Fil Logitech', 'categorie': 'Périphérique', 'sous_categorie': 'Clavier', 'prix': 120000, 'fournisseur': 'Logitech', 'stock': 90, 'garantie': 12},
    13: {'nom': 'Souris Logitech M90', 'categorie': 'Périphérique', 'sous_categorie': 'Souris', 'prix': 45000, 'fournisseur': 'Logitech', 'stock': 150, 'garantie': 12},
    14: {'nom': 'Souris Gaming Redragon', 'categorie': 'Périphérique', 'sous_categorie': 'Souris', 'prix': 95000, 'fournisseur': 'Redragon', 'stock': 100, 'garantie': 24},
    15: {'nom': 'Carte Mère ASUS B550', 'categorie': 'Composant', 'sous_categorie': 'Carte Mère', 'prix': 580000, 'fournisseur': 'ASUS', 'stock': 40, 'garantie': 36},
    16: {'nom': 'Carte Mère Gigabyte B760', 'categorie': 'Composant', 'sous_categorie': 'Carte Mère', 'prix': 650000, 'fournisseur': 'Gigabyte', 'stock': 35, 'garantie': 36},
    17: {'nom': 'Processeur Intel i5-13400', 'categorie': 'Composant', 'sous_categorie': 'Processeur', 'prix': 850000, 'fournisseur': 'Intel', 'stock': 30, 'garantie': 36},
    18: {'nom': 'Processeur Intel i7-14700', 'categorie': 'Composant', 'sous_categorie': 'Processeur', 'prix': 1450000, 'fournisseur': 'Intel', 'stock': 20, 'garantie': 36},
    19: {'nom': 'Processeur AMD Ryzen 5 7600', 'categorie': 'Composant', 'sous_categorie': 'Processeur', 'prix': 780000, 'fournisseur': 'AMD', 'stock': 25, 'garantie': 36},
    20: {'nom': 'SSD Samsung 500GB', 'categorie': 'Composant', 'sous_categorie': 'Stockage', 'prix': 350000, 'fournisseur': 'Samsung', 'stock': 80, 'garantie': 60},
    21: {'nom': 'SSD Samsung 1TB', 'categorie': 'Composant', 'sous_categorie': 'Stockage', 'prix': 550000, 'fournisseur': 'Samsung', 'stock': 60, 'garantie': 60},
    22: {'nom': 'SSD Kingston 256GB', 'categorie': 'Composant', 'sous_categorie': 'Stockage', 'prix': 220000, 'fournisseur': 'Kingston', 'stock': 100, 'garantie': 36},
    23: {'nom': 'RAM Corsair Vengeance 16GB', 'categorie': 'Composant', 'sous_categorie': 'RAM', 'prix': 320000, 'fournisseur': 'Corsair', 'stock': 70, 'garantie': 36},
    24: {'nom': 'RAM Corsair Vengeance 32GB', 'categorie': 'Composant', 'sous_categorie': 'RAM', 'prix': 520000, 'fournisseur': 'Corsair', 'stock': 45, 'garantie': 36},
    25: {'nom': 'Routeur TP-Link WiFi 6', 'categorie': 'Réseau', 'sous_categorie': 'Routeur', 'prix': 180000, 'fournisseur': 'TP-Link', 'stock': 55, 'garantie': 24},
    26: {'nom': 'Routeur D-Link AC1200', 'categorie': 'Réseau', 'sous_categorie': 'Routeur', 'prix': 150000, 'fournisseur': 'D-Link', 'stock': 60, 'garantie': 24},
    27: {'nom': 'Switch TP-Link 5 ports', 'categorie': 'Réseau', 'sous_categorie': 'Switch', 'prix': 95000, 'fournisseur': 'TP-Link', 'stock': 80, 'garantie': 24},
    28: {'nom': 'Câble Réseau RJ45 CAT6', 'categorie': 'Réseau', 'sous_categorie': 'Câble', 'prix': 25000, 'fournisseur': 'Belkin', 'stock': 200, 'garantie': 12},
    29: {'nom': 'Sacoche PC Targus 15"', 'categorie': 'Accessoire', 'sous_categorie': 'Sacoche', 'prix': 85000, 'fournisseur': 'Targus', 'stock': 100, 'garantie': 12},
    30: {'nom': 'Hub USB-C Anker 7 ports', 'categorie': 'Accessoire', 'sous_categorie': 'Hub', 'prix': 120000, 'fournisseur': 'Anker', 'stock': 90, 'garantie': 24},
    31: {'nom': 'Chargeur USB-C 65W', 'categorie': 'Accessoire', 'sous_categorie': 'Chargeur', 'prix': 65000, 'fournisseur': 'Anker', 'stock': 120, 'garantie': 12},
    32: {'nom': 'Câble HDMI 2.0 2m', 'categorie': 'Accessoire', 'sous_categorie': 'Câble', 'prix': 35000, 'fournisseur': 'Belkin', 'stock': 150, 'garantie': 12},
    33: {'nom': 'Webcam Logitech C270', 'categorie': 'Périphérique', 'sous_categorie': 'Webcam', 'prix': 190000, 'fournisseur': 'Logitech', 'stock': 45, 'garantie': 12},
    34: {'nom': 'Microphone Blue Yeti', 'categorie': 'Périphérique', 'sous_categorie': 'Microphone', 'prix': 320000, 'fournisseur': 'Blue', 'stock': 30, 'garantie': 24},
    35: {'nom': "Station d'accueil Dell", 'categorie': 'Périphérique', 'sous_categorie': 'Station', 'prix': 450000, 'fournisseur': 'Dell', 'stock': 25, 'garantie': 24},
    36: {'nom': 'Disque Externe Seagate 1TB', 'categorie': 'Accessoire', 'sous_categorie': 'Stockage', 'prix': 220000, 'fournisseur': 'Seagate', 'stock': 50, 'garantie': 36},
    37: {'nom': 'Disque Externe Seagate 2TB', 'categorie': 'Accessoire', 'sous_categorie': 'Stockage', 'prix': 350000, 'fournisseur': 'Seagate', 'stock': 40, 'garantie': 36},
    38: {'nom': 'Carte WiFi USB TP-Link', 'categorie': 'Réseau', 'sous_categorie': 'WiFi', 'prix': 65000, 'fournisseur': 'TP-Link', 'stock': 70, 'garantie': 12},
    39: {'nom': 'Multiprise Parafoudre Philips', 'categorie': 'Accessoire', 'sous_categorie': 'Électricité', 'prix': 45000, 'fournisseur': 'Philips', 'stock': 80, 'garantie': 24},
    40: {'nom': 'Support PC Portable', 'categorie': 'Accessoire', 'sous_categorie': 'Support', 'prix': 55000, 'fournisseur': 'Amazon', 'stock': 60, 'garantie': 12},
}

print(f"\n {len(produits)} produits définis")

# =============================================
# 3. LISTES POUR LES DONNÉES
# =============================================

# Noms malgaches
noms_malgaches = [
    'RAKOTO Jean', 'RANDRIANARIVO Marie', 'RABEARISON Pierre', 
    'RAZAFINDRAKOTO Lala', 'ANDRIAMANALINA Éric', 'RAKOTONIRINA Soa',
    'RABENANDRASANA Herizo', 'RANDRIAMAMPIANINA Voahary', 'RAHARISON Lanto',
    'RATSIMANDRAVA Nirina', 'RAVELOMANANA Jean', 'RAZAFIMAHATRATRA Sarobidy',
    'ANDRIANJAFY Tovo', 'RAKOTONDRABARY Marie', 'RANAIVOARISOA Faniry',
    'RAZANAMPARANY Tiana', 'RATSIMBAZAFY Haja', 'RAKOTOVAO Emile',
    'RANDRIAMBOAVONJY Saholy', 'ANDRIANTSILAVO Ny Aina',
    'RAVAHAJANAHARY Harivony', 'RANDRIAMANANJARA Fanoherana',
    'RAKOTOFIRINGA Lova', 'RASOANANDRASANA Sitraka',
    'ANDRIAMAMPIANINA Tiavina', 'RAZAKANDRAINA Hery',
    'RANDRIAMAMPIANINA Anjara', 'RAKOTOZAFY Tafita',
    'RABEHAJA Fy', 'RANDRIAMBOAVONJY Heriniaina',
    'RAHOLINIRINA Sariaka', 'ANDRIAMAHOLISOA Ny Avo',
    'RAKOTONDRAZAKA Tovo', 'RANDRIANASOLO Naina',
    'RAVAHINIRINA Soa', 'RAZAFINDRABE Hanta',
    'RANDRIANANTENAINA Feno', 'RAKOTOMALALA Fenosoa',
    'RABEARIVELO Lalaina', 'RATSIMBAHARISON Aina',
    'ANDRIAMAHATRATRA Faneva', 'RAKOTOMANGA Herilala',
    'RANDRIAMIARANTSOA Tiana', 'RAZAFINJATOVO Ny Aina',
    'RAKOTONIAINA Lova', 'ANDRIANTSIMBA Tafita',
    'RANDRIAMANANTSOA Heritiana', 'RAZANAKOTOARISOA Fano',
    'RAKOTOMALALA Fenosoa', 'ANDRIAMANANJARA Tovo'
]

# Quartiers d'Antananarivo
quartiers = [
    'Analakely', 'Ambohijatovo', 'Antanimena', 'Ankorondrano', 
    '67 Ha', 'Ivato', 'Talatamaty', 'Andoharanofotsy', 
    'Mahamasina', 'Ankadifotsy', 'Isoraka', 'Anosy', 
    'Ampefiloha', 'Soavimasoandro', 'Antsahavola', 'Faravohitra'
]

# Professions
professions = [
    'Ingénieur', 'Enseignant', 'Étudiant', 'Commerçant', 
    'Médecin', 'Informaticien', 'Fonctionnaire', 'Comptable',
    'Avocat', 'Architecte', 'Mécanicien', 'Coiffeur',
    'Infirmier', 'Entrepreneur', 'Agriculteur', 'Chauffeur'
]

# Moyens de paiement
moyens_paiement = ['Espèce', 'CB', 'Mvola', 'Orange Money', 'Virement']

# =============================================
# 4. GÉNÉRATION DES CLIENTS (200 clients)
# =============================================

print("\n Génération des clients...")

clients = []
for i in range(1, 201):
    nom = random.choice(noms_malgaches)
    age = random.randint(18, 65)
    profession = random.choice(professions)
    if age < 22:
        profession = 'Étudiant'
    if age > 55:
        profession = random.choice(['Retraité', 'Fonctionnaire', 'Commerçant'])
    sexe = random.choice(['M', 'F'])
    quartier = random.choice(quartiers)
    telephone = f"0{random.randint(32, 34)} {random.randint(10, 99)} {random.randint(100, 999)} {random.randint(10, 99)}"
    
    clients.append({
        'ID': i,
        'Nom': nom,
        'Telephone': telephone,
        'Quartier': quartier,
        'Profession': profession,
        'Sexe': sexe,
        'Age': age
    })

print(f" {len(clients)} clients générés")

# =============================================
# 5. GÉNÉRATION DES VENTES (3000 transactions sur 3 ans)
# =============================================

print("\n Génération des transactions (2023-2025)...")

nombre_ventes = 3000
remises = [0, 5, 10, 15, 20]
poids_remises = [0.45, 0.25, 0.18, 0.08, 0.04]

ventes = []

for i in range(1, nombre_ventes + 1):
    # Choix aléatoire d'un produit
    id_produit = random.choice(list(produits.keys()))
    produit = produits[id_produit]
    
    # Choix aléatoire d'un client
    client = random.choice(clients)
    
    # Quantité (1 à 3)
    quantite = random.randint(1, 3)
    
    # Prix
    prix = produit['prix']
    
    # Remise
    remise = random.choices(remises, weights=poids_remises)[0]
    if prix > 3000000:
        remise = random.choice([0, 5, 10])
    
    # Calcul du CA
    ca = quantite * prix * (1 - remise / 100)
    
    # Date sur 3 ans (2023-2025)
    annee = random.choice([2023, 2024, 2025])
    mois = random.randint(1, 12)
    
    # Saisonnalité
    if mois in [11, 12]:
        jour = random.randint(1, 30)
    elif mois in [9, 10]:
        jour = random.randint(1, 30)
    elif mois in [6, 7, 8]:
        jour = random.randint(1, 30)
    else:
        jour = random.randint(1, 28)
    
    date_vente = datetime(annee, mois, jour)
    
    # Moyen de paiement
    paiement = random.choice(moyens_paiement)
    
    # Statut de la commande
    statut = random.choices(['Livré', 'En cours', 'Annulé'], weights=[0.85, 0.10, 0.05])[0]
    
    # Ajout de la vente
    ventes.append({
        'ID': i,
        'Date': date_vente.strftime('%d/%m/%Y'),
        'Annee': annee,
        'Mois': mois,
        'Client': client['Nom'],
        'ID_Client': client['ID'],
        'ID_Produit': id_produit,
        'Produit': produit['nom'],
        'Categorie': produit['categorie'],
        'Sous_Categorie': produit['sous_categorie'],
        'Quantite': quantite,
        'Prix_Unitaire': prix,
        'Remise': remise,
        'Paiement': paiement,
        'Quartier': client['Quartier'],
        'Statut': statut,
        'CA': round(ca, 2)
    })

print(f" {len(ventes)} transactions générées")

# =============================================
# 6. CRÉATION DU FICHIER EXCEL
# =============================================

print("\n Création du fichier Excel...")

# Création du classeur
wb = Workbook()

# Styles pour les en-têtes
style_entete = Font(bold=True, color="FFFFFF", size=11)
fond_entete = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
alignement_centre = Alignment(horizontal="center", vertical="center")
bordure = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# =============================================
# 6.1 FEUILLE 1 : VENTES_COSMOS
# =============================================

print("    Création de la feuille 'Ventes_COSMOS'...")

ws_ventes = wb.active
ws_ventes.title = "Ventes_COSMOS"

# En-têtes de la feuille Ventes
entetes_ventes = ['ID_Vente', 'Date_Vente', 'Année', 'Mois', 'Nom_Client', 'ID_Client',
                  'ID_Produit', 'Produit', 'Catégorie', 'Sous-Catégorie',
                  'Quantité', 'Prix_Unitaire_Ar', 'Remise_%', 'Moyen_Paiement',
                  'Quartier', 'Statut', 'CA_Ar']

# Écrire les en-têtes
for col, entete in enumerate(entetes_ventes, 1):
    cellule = ws_ventes.cell(row=1, column=col, value=entete)
    cellule.font = style_entete
    cellule.fill = fond_entete
    cellule.alignment = alignement_centre
    cellule.border = bordure

# Écrire les données des ventes
for ligne, vente in enumerate(ventes, 2):
    ws_ventes.cell(row=ligne, column=1, value=vente['ID'])
    ws_ventes.cell(row=ligne, column=2, value=vente['Date'])
    ws_ventes.cell(row=ligne, column=3, value=vente['Annee'])
    ws_ventes.cell(row=ligne, column=4, value=vente['Mois'])
    ws_ventes.cell(row=ligne, column=5, value=vente['Client'])
    ws_ventes.cell(row=ligne, column=6, value=vente['ID_Client'])
    ws_ventes.cell(row=ligne, column=7, value=vente['ID_Produit'])
    ws_ventes.cell(row=ligne, column=8, value=vente['Produit'])
    ws_ventes.cell(row=ligne, column=9, value=vente['Categorie'])
    ws_ventes.cell(row=ligne, column=10, value=vente['Sous_Categorie'])
    ws_ventes.cell(row=ligne, column=11, value=vente['Quantite'])
    ws_ventes.cell(row=ligne, column=12, value=vente['Prix_Unitaire'])
    ws_ventes.cell(row=ligne, column=13, value=vente['Remise'])
    ws_ventes.cell(row=ligne, column=14, value=vente['Paiement'])
    ws_ventes.cell(row=ligne, column=15, value=vente['Quartier'])
    ws_ventes.cell(row=ligne, column=16, value=vente['Statut'])
    ws_ventes.cell(row=ligne, column=17, value=vente['CA'])

# Ajuster les largeurs des colonnes
largeurs = [12, 14, 10, 10, 20, 12, 12, 25, 14, 16, 10, 18, 12, 16, 14, 12, 16]
for i, largeur in enumerate(largeurs, 1):
    ws_ventes.column_dimensions[get_column_letter(i)].width = largeur

print("    Feuille 'Ventes_COSMOS' créée avec", len(ventes), "lignes")

# =============================================
# 6.2 FEUILLE 2 : PRODUITS_COSMOS
# =============================================

print("    Création de la feuille 'Produits_COSMOS'...")

ws_produits = wb.create_sheet("Produits_COSMOS")

# En-têtes des produits
entetes_produits = ['ID_Produit', 'Nom_Produit', 'Catégorie', 'Sous-Catégorie', 
                    'Prix_Vente_Ar', 'Fournisseur', 'Stock', 'Garantie_Mois']

for col, entete in enumerate(entetes_produits, 1):
    cellule = ws_produits.cell(row=1, column=col, value=entete)
    cellule.font = style_entete
    cellule.fill = fond_entete
    cellule.alignment = alignement_centre

# Écrire les produits
for id_prod, prod in produits.items():
    ligne = id_prod + 1
    ws_produits.cell(row=ligne, column=1, value=id_prod)
    ws_produits.cell(row=ligne, column=2, value=prod['nom'])
    ws_produits.cell(row=ligne, column=3, value=prod['categorie'])
    ws_produits.cell(row=ligne, column=4, value=prod['sous_categorie'])
    ws_produits.cell(row=ligne, column=5, value=prod['prix'])
    ws_produits.cell(row=ligne, column=6, value=prod['fournisseur'])
    ws_produits.cell(row=ligne, column=7, value=prod['stock'])
    ws_produits.cell(row=ligne, column=8, value=prod['garantie'])

# Ajuster les largeurs
largeurs_produits = [14, 30, 16, 20, 18, 18, 12, 16]
for i, largeur in enumerate(largeurs_produits, 1):
    ws_produits.column_dimensions[get_column_letter(i)].width = largeur

print("    Feuille 'Produits_COSMOS' créée avec", len(produits), "produits")

# =============================================
# 6.3 FEUILLE 3 : CLIENTS_COSMOS
# =============================================

print("    Création de la feuille 'Clients_COSMOS'...")

ws_clients = wb.create_sheet("Clients_COSMOS")

# En-têtes des clients
entetes_clients = ['ID_Client', 'Nom_Complet', 'Téléphone', 'Quartier', 
                   'Profession', 'Sexe', 'Âge']

for col, entete in enumerate(entetes_clients, 1):
    cellule = ws_clients.cell(row=1, column=col, value=entete)
    cellule.font = style_entete
    cellule.fill = fond_entete
    cellule.alignment = alignement_centre

# Écrire les clients
for client in clients:
    ligne = client['ID'] + 1
    ws_clients.cell(row=ligne, column=1, value=client['ID'])
    ws_clients.cell(row=ligne, column=2, value=client['Nom'])
    ws_clients.cell(row=ligne, column=3, value=client['Telephone'])
    ws_clients.cell(row=ligne, column=4, value=client['Quartier'])
    ws_clients.cell(row=ligne, column=5, value=client['Profession'])
    ws_clients.cell(row=ligne, column=6, value=client['Sexe'])
    ws_clients.cell(row=ligne, column=7, value=client['Age'])

# Ajuster les largeurs
largeurs_clients = [12, 24, 18, 16, 18, 8, 10]
for i, largeur in enumerate(largeurs_clients, 1):
    ws_clients.column_dimensions[get_column_letter(i)].width = largeur

print("    Feuille 'Clients_COSMOS' créée avec", len(clients), "clients")

# =============================================
# 6.4 FEUILLE 4 : STATISTIQUES_COSMOS
# =============================================

print("    Création de la feuille 'Statistiques_COSMOS'...")

ws_stats = wb.create_sheet("Statistiques_COSMOS")

# Style pour les statistiques
style_titre = Font(bold=True, size=14)
style_sous_titre = Font(bold=True, size=12)

# Titre
ws_stats.cell(row=1, column=1, value="STATISTIQUES COSMOS - MATÉRIEL INFORMATIQUE")
ws_stats.cell(row=1, column=1).font = style_titre
ws_stats.merge_cells('A1:E1')

# Statistiques générales
ws_stats.cell(row=3, column=1, value="STATISTIQUES GÉNÉRALES")
ws_stats.cell(row=3, column=1).font = style_sous_titre

stats_generales = [
    ("CA Total", sum(v['CA'] for v in ventes)),
    ("Nombre de ventes", len(ventes)),
    ("Panier moyen", sum(v['CA'] for v in ventes) / len(ventes)),
    ("Clients uniques", len(set(v['Client'] for v in ventes))),
    ("Produits vendus", len(set(v['ID_Produit'] for v in ventes))),
    ("Quartiers actifs", len(set(v['Quartier'] for v in ventes))),
]

row = 4
for label, value in stats_generales:
    ws_stats.cell(row=row, column=1, value=label)
    if isinstance(value, float):
        ws_stats.cell(row=row, column=2, value=round(value, 2))
    else:
        ws_stats.cell(row=row, column=2, value=value)
    row += 1

# Top 5 produits
ws_stats.cell(row=12, column=1, value="TOP 5 PRODUITS LES PLUS VENDUS")
ws_stats.cell(row=12, column=1).font = style_sous_titre

# Compter les ventes par produit
ventes_par_produit = {}
for vente in ventes:
    produit = vente['Produit']
    if produit in ventes_par_produit:
        ventes_par_produit[produit] += vente['Quantite']
    else:
        ventes_par_produit[produit] = vente['Quantite']

top_produits = sorted(ventes_par_produit.items(), key=lambda x: x[1], reverse=True)[:5]

row = 13
for i, (produit, qte) in enumerate(top_produits, 1):
    ws_stats.cell(row=row, column=1, value=f"{i}. {produit}")
    ws_stats.cell(row=row, column=2, value=f"{qte} unités")
    row += 1

# Top 5 quartiers par CA
ws_stats.cell(row=20, column=1, value="TOP 5 QUARTIERS PAR CA")
ws_stats.cell(row=20, column=1).font = style_sous_titre

ca_par_quartier = {}
for vente in ventes:
    quartier = vente['Quartier']
    if quartier in ca_par_quartier:
        ca_par_quartier[quartier] += vente['CA']
    else:
        ca_par_quartier[quartier] = vente['CA']

top_quartiers = sorted(ca_par_quartier.items(), key=lambda x: x[1], reverse=True)[:5]

row = 21
for i, (quartier, ca) in enumerate(top_quartiers, 1):
    ws_stats.cell(row=row, column=1, value=f"{i}. {quartier}")
    ws_stats.cell(row=row, column=2, value=f"{ca:,.2f} Ar")
    row += 1

# Moyens de paiement
ws_stats.cell(row=28, column=1, value="MOYENS DE PAIEMENT")
ws_stats.cell(row=28, column=1).font = style_sous_titre

paiements = {}
for vente in ventes:
    paiement = vente['Paiement']
    if paiement in paiements:
        paiements[paiement] += 1
    else:
        paiements[paiement] = 1

row = 29
for paiement, nb in sorted(paiements.items(), key=lambda x: x[1], reverse=True):
    pourcentage = (nb / len(ventes)) * 100
    ws_stats.cell(row=row, column=1, value=paiement)
    ws_stats.cell(row=row, column=2, value=f"{nb} ({pourcentage:.1f}%)")
    row += 1

# Ventes par année
ws_stats.cell(row=36, column=1, value="VENTES PAR ANNÉE")
ws_stats.cell(row=36, column=1).font = style_sous_titre

ventes_par_annee = {}
for vente in ventes:
    annee = vente['Annee']
    if annee in ventes_par_annee:
        ventes_par_annee[annee] += vente['CA']
    else:
        ventes_par_annee[annee] = vente['CA']

row = 37
for annee, ca in sorted(ventes_par_annee.items()):
    ws_stats.cell(row=row, column=1, value=f"Année {annee}")
    ws_stats.cell(row=row, column=2, value=f"{ca:,.2f} Ar")
    row += 1

# Ajuster les largeurs
ws_stats.column_dimensions['A'].width = 35
ws_stats.column_dimensions['B'].width = 30

print("    Feuille 'Statistiques_COSMOS' créée")

# =============================================
# 7. SAUVEGARDE DU FICHIER
# =============================================

print("\n Sauvegarde du fichier...")

nom_fichier = 'Ventes_COSMOS_Complet.xlsx'
wb.save(nom_fichier)

print("\n" + "=" * 80)
print(" FICHIER EXCEL CRÉÉ AVEC SUCCÈS !")
print("=" * 80)
print(f"\n Fichier : {nom_fichier}")
print(f" Feuilles :")
print(f"   - Ventes_COSMOS : {len(ventes)} transactions (2023-2025)")
print(f"   - Produits_COSMOS : {len(produits)} produits")
print(f"   - Clients_COSMOS : {len(clients)} clients")
print(f"   - Statistiques_COSMOS : Résumé des analyses")
print("=" * 80)

# =============================================
# 8. RÉCAPITULATIF DES STATISTIQUES
# =============================================

print("\n RÉCAPITULATIF DES STATISTIQUES")
print("-" * 60)

ca_total = sum(v['CA'] for v in ventes)
print(f" CA Total : {ca_total:,.2f} Ar")

panier_moyen = ca_total / len(ventes)
print(f" Panier moyen : {panier_moyen:,.2f} Ar")

clients_uniques = len(set(v['Client'] for v in ventes))
print(f" Clients uniques : {clients_uniques}")

print(f"\n Ventes par année :")
for annee, ca in sorted(ventes_par_annee.items()):
    print(f"   {annee} : {ca:,.2f} Ar ({len([v for v in ventes if v['Annee'] == annee])} ventes)")

print(f"\n Top 3 produits :")
for i, (prod, qte) in enumerate(top_produits[:3], 1):
    print(f"   {i}. {prod} : {qte} unités")

print(f"\n Top 3 quartiers :")
for i, (quartier, ca) in enumerate(top_quartiers[:3], 1):
    print(f"   {i}. {quartier} : {ca:,.2f} Ar")

print(f"\n Moyens de paiement :")
for paiement, nb in sorted(paiements.items(), key=lambda x: x[1], reverse=True):
    pourcentage = (nb / len(ventes)) * 100
    print(f"   • {paiement} : {nb} ({pourcentage:.1f}%)")

print("\n" + "=" * 80)
print(" FIN DE LA COLLECTE DE DONNÉES")
print("=" * 80)
