from Niveau0 import niveau0_standard
import matplotlib.pyplot as plt

#Proportion du total de valeur par type service
def Niveau4_3():
    donnees = niveau0_standard()
    service= ['4205', '0807', '1505', '2235', '1606', '4104', '1097', '4116', '4103', '0027' ]
    ordre = list(service)
    dictionnaire= {}
    resultat = []

    for ligne in donnees :
        SERVICE = ligne['SERVICE'] 

        if str(SERVICE) in service :
            if str(SERVICE) not in dictionnaire:
                dictionnaire[str(SERVICE)]=[]
            dictionnaire[str(SERVICE)].append(float(str(ligne['VALHT']).replace("," , ".")))
    
    for service, valht in dictionnaire.items(): 
        if isinstance(valht,list): #isinstance = verifie que c'est une list
            dictionnaire[service] = sum(valht)
    total = sum(dictionnaire.values())

    valeurs = []

    for service in ordre :
        valeurs.append(dictionnaire[service])
        pourcentage = round(100 * dictionnaire[service] / total, 2)
        resultat.append({"service": service, "pourcentage": pourcentage})
    
    print(resultat, "%")

    plt.pie(valeurs, labels=ordre, autopct=lambda p: '%1.2f%%' % p if p > 10.87 else '')  
    plt.ylabel("VALHT")
    plt.show()

Niveau4_3()