# La bibliothèques Matplotlib pour créer des graphiques et lire le fichier csv
import csv
import matplotlib.pyplot as plt

# Ouvrir le fichier csv
with open("mvtpdt.csv", "r", encoding="utf-8-sig", newline="") as fichier:

    # Lire les données avec le ";"
    # DicReader: lit chaque ligne sous forme de dictionnaire avec les noms des colonnes
    lecture = csv.DictReader(fichier, delimiter=";")

    # Initialiser les deictionnaires
    # somme: enregistre la quantitié de chaque magasin
    # comptage: enregistre la quantité de mouvements de chaque magasin
    somme = {} 
    comptage = {}

    # parcourir les lignes du fichier
    for ligne in lecture:

        # ligne["MAGASIN"]: récupère le numéro du magasin
        magasin = ligne["MAGASIN"]

        # ligne["QUANTITE"]: récupère la quantité.
        quantite = float(ligne["QUANTITE"].replace(",", "."))

        if magasin not in somme:
            somme[magasin] = 0
            comptage[magasin] = 0

        # ajouter la quantité au total du magasin    
        somme[magasin] += quantite

        # ajouter un mouvement au compteur
        comptage[magasin] += 1

    # Calculer la moyenne pour chaque magasin
    MOYENNE = {}

    for magasin in somme:
        MOYENNE[magasin] = somme[magasin] / comptage[magasin]

    # Préparer les données pour le graphique
    MAGASIN = list(MOYENNE.keys())
    QUANTITES = list(MOYENNE.values())

    # afficher les moyennes calculées
    print(MOYENNE)

    # Tracer la courbe, les jours en abcisse et les ventes en ordonnée
    # marker="o": choisir un cercle sur chaque point
    # color="blue": choisir la coleur bleue
    # label="Ventes": donner un nom pour la légende
    plt.bar(MAGASIN, QUANTITES, color="blue")

    # Ajouter un titre au graphique
    plt.title("Quantité moyenne de mouvements par magasin")

    # Ajouter le nom de l'axe horizontal (X)
    plt.xlabel("MAGASIN")

    # Ajouter le nom de l'axe vertical (Y)
    plt.ylabel("Quantité moyenne")

    # Afficher une grille pour faciliter la lecture du graphique
    plt.grid(axis="y")

    # Afficher la légende (le nom de la courbe)
    # plt.legend()

    # afficher le résultat final
    plt.show()




