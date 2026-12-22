from Niveau0 import niveau0_avec_pd
import pandas as pd

#5.1)La proportion du nombre de mouvements par type de mouvement pour chaque année

def niveau5_1():
    affichage = niveau0_avec_pd()

    types= {"Dispensation": 7, "Transfert": 30, "Perte": 21, "Livraison": 1, "pret": 20, "Destruction": 22}


    datetype = affichage.loc[:, ["DATEMVT", "TYPEMVT"]]
    datetype["DATEMVT"] = datetype["DATEMVT"].str[-4:]

    type_par_an = {}

    for _, ligne in datetype.iterrows():
        if int(ligne["TYPEMVT"]) in types.values():
            annee = ligne["DATEMVT"]
            type_mvt = int(ligne["TYPEMVT"])

            if annee not in type_par_an:
                type_par_an[annee] = {}

            type_par_an[annee][type_mvt] = type_par_an[annee].get(type_mvt, 0) + 1
    for annee, mouvements in type_par_an.items():

        total = sum(mouvements.values())

        for type_mvt in mouvements:
            mouvements[type_mvt] = round((mouvements[type_mvt] / total) * 100, 0)
            mouvements[type_mvt] = int(mouvements[type_mvt])
    print(type_par_an)


niveau5_1()