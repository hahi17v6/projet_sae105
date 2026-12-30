import pandas as pd
from Niveau0 import niveau0_avec_pd
#Le prix moyen par jour de la semaine pour les 4 principaux services
def niveau3_4() : 
    tableau_csv = niveau0_avec_pd()

    # pour changer le format de la date
    tableau_csv["DATEMVT"] = pd.to_datetime(tableau_csv["DATEMVT"], format="%d/%m/%Y")

    # créer une colonne appellée jour avec le nom du jour de la semaine
    tableau_csv["jour"] = tableau_csv["DATEMVT"].dt.day_name()

    # Garder les lignes qui respecte les conditions suiventes
    tableau_csv = tableau_csv[(tableau_csv["SERVICE"] != str(-1)) & (tableau_csv["QUANTITE"] != 0)]

    # Prix de chaque ligne
    tableau_csv["prix_unitaire"] = tableau_csv["VALHT"] / tableau_csv["QUANTITE"]

    # combien de fois apparait chaque service, classer de + au - , garder les 4 premier, numéroté de 1 à 4
    quatres_services_principaux = tableau_csv["SERVICE"].value_counts().head(4).index

    # True si les 4 1er services sont dans la liste
    quatres_1er_services = tableau_csv[tableau_csv["SERVICE"].isin(quatres_services_principaux)]

    # Calculer la moyenne
    print(quatres_1er_services.groupby("jour")["prix_unitaire"].mean())

    # affiche un tableu croisé
    print(quatres_1er_services.pivot_table(index="SERVICE", columns="jour", values="prix_unitaire", aggfunc="mean"))
    quatres_1er_services.pivot_table(index="jour", columns="SERVICE", values="prix_unitaire", aggfunc="mean").reindex(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]).set_axis(["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]).plot(title="Prix moyen par jour de la semaine pour les 4 principaux services").figure.savefig("niveau3_4.pdf", bbox_inches="tight")
    
    
