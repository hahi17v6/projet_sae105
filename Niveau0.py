import pandas as pd
import csv 
from pathlib import Path
from zipfile import ZipFile
import io


usr = input("Voulez vous ouvrir medoc2026 ou plutot medocs: ")

def niveau0_avec_pd():   
    if str(usr) == "medoc2026": 
        medocs_zip = Path('./Cahier_des_charges_et_données/mouvements_medocs_2026.zip')
        nom_fichier = 'mvtpdt_2026.csv'            

    elif str(usr) == "medocs":
        medocs_zip = Path('./Cahier_des_charges_et_données/medocs_mouvements.zip')   
        nom_fichier= 'mvtpdt.csv'
    
    else: 
         print("???")
         return None

    with ZipFile(medocs_zip, 'r' ) as zip : 
        with zip.open(nom_fichier , 'r') as fichier :
            lecture= pd.read_csv(fichier , sep = ";" )
            print(lecture)
        return lecture


#on va dire que ya moins de 1% d'erreur 
def niveau0_standard():

    

    if usr == "medoc2026":
        medocs_zip = Path('./Cahier_des_charges_et_données/mouvements_medocs_2026.zip')
        nom_fichier = 'mvtpdt_2026.csv'
    
    elif usr == "medocs":
        # path represente le chemin vers le ficher zip
        medocs_zip = Path('./Cahier_des_charges_et_données/medocs_mouvements.zip')   
        nom_fichier = 'mvtpdt.csv'

    else: 
        print("Choix invalide : tapez 'medoc2026' ou 'medocs'")
        return None

    # ZipFile permet d'ouvrir une archive ZIP
    with ZipFile(medocs_zip, 'r') as archive:

        # zip.open permet d'ouvrir directement le csv dans le zip
        with archive.open(nom_fichier) as fichier:
            f = io.TextIOWrapper(fichier, encoding='utf-8')  # essaie 'latin-1' si erreur
            # lecture permet de parcourir les lignes
            # delimiter indique les colonnes sont séparées par des points-vergules
            lecture = csv.DictReader(f, delimiter=";")

            # affiche le type de l'objet
            print(type(lecture))

            donnees = []
            for ligne in lecture:
                donnees.append(ligne)

    # affiche seulement la taille et les premières lignes (pas tout le fichier)
    print(len(donnees), "n de lignes total")
    for ligne in donnees[:5]:
        print(ligne)

    return donnees


if __name__ == "__main__":
    donnees = niveau0_standard()