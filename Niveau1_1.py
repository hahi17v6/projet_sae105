# La bibliothèques Matplotlib pour créer des graphiques
import matplotlib.pyplot as plt
from Niveau0 import niveau0_standard


#La quantité moyenne des mouvements de médicaments par magasin
def niveau1_1():
    # recuperer les données relever en niveau0
    donnees = niveau0_standard()

    # somme: enregistre la quantitié de chaque magasin
    # comptage: enregistre la quantité de mouvements de chaque magasin
    somme = {}
    comptage = {}

    # parcourir les lignes du fichier
    for ligne in donnees:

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

    # Tracer un diagramme en barres, les magasins en abscisse et la quantité moyenne en ordonnée
    # color="blue": choisir la couleur bleue
    plt.bar(MAGASIN, QUANTITES, color="blue")

    # Ajouter un titre au graphique
    plt.title("Quantité moyenne par mouvement et par magasin")

    # Ajouter le nom de l'axe horizontal (X)
    plt.xlabel("MAGASIN")

    # Ajouter le nom de l'axe vertical (Y)
    plt.ylabel("Quantité moyenne")

    # Afficher une grille pour faciliter la lecture du graphique
    plt.grid(axis="y")

    # afficher le résultat final
    plt.show()