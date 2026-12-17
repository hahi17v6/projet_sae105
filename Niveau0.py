import pandas as pd
import csv 
from pathlib import Path
from zipfile import ZipFile



def niveau0_avec_pd():
    
    usr = input("Voulez vous ouvrir medoc2026 ou plutot medocs: ")
   
    if str(usr) == "medoc2026": 
        medocs_zip = Path('./Cahier_des_charges_et_données/mouvements_medocs_2026.zip')
        nom_fichier = 'mvtpdt_2026.csv'            

    elif str(usr) == "medocs":
        medocs_zip = Path('./Cahier_des_charges_et_données/medocs_mouvements.zip')   
        nom_fichier= 'mvtpdt.csv'
    
    else: 
         print("???")
         return

    with ZipFile(medocs_zip, 'r' ) as zip : 
        with zip.open(nom_fichier , 'r') as fichier :
            lecture= pd.read_csv(fichier , sep = ";" )
            print(lecture)
        return lecture


#on va dire que ya moins de 1% d'erreur 

def niveau0_standard():

    usr = input("Voulez vous ouvrir medoc2026 ou plutot medocs: ")

    if str(usr) == "medoc2026":
        medocs_zip = Path('./Cahier_des_charges_et_données/mouvements_medocs_2026.zip')
        nom_fichier = 'mvtpdt_2026.csv'
    
    elif str(usr) == "medocs":
        # path represente le chemin vers le ficher zip
        medocs_zip = Path('./Cahier_des_charges_et_données/medocs_mouvements.zip')   
        nom_fichier= 'mvtpdt.csv'

    else: 
         print("???")
         return
    # ZipFile permet d'ouvrir une archive ZIP
    with ZipFile(medocs_zip, 'r' ) as zip : 

        # zip.open permet d'ouvrir directement le csv dans le zip
        with zip.open(nom_fichier , 'r') as fichier :

            # lecture permet de parcourir les lignes
            # delimiter indique les colonnes sont séparées par des points-vergules
            lecture= csv.reader(fichier , delimiter=";" )

            # affiche le type de l'objet
            print(type(lecture))


            for csv in lecture:
                print(csv)
            return lecture




