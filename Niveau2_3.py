import pandas as pd
from Niveau0 import niveau0_avec_pd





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

#dispensation: c'est l8 donc : 7
#tranfert : c'est l18 donc : 30
#perte : cest l14 donc : 21
# Livraison: l2 donc : 3
#pret : l13 donc: 20
#destruction : l15 donc : 22





#La proportion de mouvements par type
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
        type_pourcent = int(type_pourcent.replace("%" , " "))
        resultat.append({"mouvement": mouvement, "pourcentage":type_pourcent})    
    df = pd.DataFrame(resultat)
    df.plot(kind="bar", x="mouvement", y="pourcentage", color="red", title="Proportion de mouvements par type de mouvement", legend=False).figure.savefig("niveau2_3.pdf", bbox_inches="tight")



