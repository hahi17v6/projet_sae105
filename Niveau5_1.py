from Niveau0 import niveau0_avec_pd


#5.1)La proportion du nombre de mouvements par type de mouvement pour chaque année

#2.3)
#La proportion de mouvements par type

def niveau5_1() :
    affichage = niveau0_avec_pd()
    
    types= {"Dispensation": 7, "Transfert": 30, "Perte": 21, "Livraison": 1, "pret": 20, "Destruction": 22}
    datemvt= affichage.loc[: ; "DATEMVT"[-1:-5]].drop_duplicates()
    typemvtdate = {}
    for ligne in datemvt :
        typemvtdate = affichage.loc[: ,"TYPEMVT".keys()]
        
        




    def niveau2_3():
    affichage = niveau0_avec_pd()
    typemvt = affichage.loc[: ,"TYPEMVT"]
    print(typemvt)
    types= {"Dispensation": 7, "Transfert": 30, "Perte": 21, "Livraison": 1, "pret": 20, "Destruction": 22}
    resultat = []
    for mouvement, code in types.items() :
        type_pourcent = int (100 * (typemvt == code).sum() / len(typemvt))
        type_pourcent = str(type_pourcent) + "%"
        print(mouvement , type_pourcent)
        resultat.append({"mouvement": mouvement, "pourcentage": type_pourcent})    
    df = pd.DataFrame(resultat)




def niveau2_3_savoir_qui_est_quoi():
    typemvt = pd.read_excel("./Cahier_des_charges_et_données/MvtPdtPharma.xls").iloc[2:19,2]
    typemvt = pd.to_numeric(typemvt).ffill().drop_duplicates()


    descrip= pd.read_excel("./Cahier_des_charges_et_données/MvtPdtPharma.xls").iloc[2:19,3]
    descrip = descrip.loc[typemvt.index]

    tableau = pd.DataFrame({
    "TYPEMVT": typemvt,
    "Description": descrip
    })
    print(tableau)