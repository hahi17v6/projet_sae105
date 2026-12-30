
import tkinter as tk
from tkinter import ttk
import webbrowser
import os 

# niveau1_1.py
from Niveau1_1 import niveau1_1
from Niveau2_3 import niveau2_3
from Niveau3_4 import niveau3_4
from Niveau4_3 import Niveau4_3
from Niveau5_1 import niveau5_1


def choisir_niveau(event=None):

    niveau = list_niveaux.get()

    if niveau == "La quantité moyenne des mouvements de médicaments par magasin":
        niveau1_1()

    elif niveau == "La proportion de mouvements par type":
        niveau2_3()
        webbrowser.open(os.path.abspath("./niveau2_3.pdf"))
    elif niveau == "Le prix moyen par jour de la semaine pour les 4 principaux services":
        niveau3_4()
        webbrowser.open(os.path.abspath("./niveau3_4.pdf"))


    elif niveau == "Proportion du total de valeur par type service":
        Niveau4_3()

    elif niveau == "La proportion du nombre de mouvements par type de mouvement pour chaque année":
        niveau5_1()

    else:
        print("Veuillez sélectionner un niveau")


window = tk.Tk()

window.title("Interface graphique projet")
window.geometry("1080x720")
window.minsize(480, 360)
window.config(background='#99ebe9')

frame = tk.Frame(window, background='#99ebe9')

label_title = tk.Label(frame, text="Bienvenue sur l'interface", font=("Courier", 50), background='#99ebe9', foreground='white')
label_title.pack()

label_title = tk.Label(frame, text="Cette interface est fait par PESMAMAD et DENDANE", font=("Courier", 20), background='#99ebe9', foreground='white')
label_title.pack(pady=15)

label_niveau = tk.Label(frame, text="Choisissez votre niveau :", font=("Courier", 20), background='#99ebe9', foreground='white')
label_niveau.pack(pady=10)

niveaux = ["La quantité moyenne des mouvements de médicaments par magasin", "La proportion de mouvements par type", "Le prix moyen par jour de la semaine pour les 4 principaux services", "Proportion du total de valeur par type service", "La proportion du nombre de mouvements par type de mouvement pour chaque année"]

list_niveaux = ttk.Combobox(frame, values=niveaux, font=("Courier", 15), state="readonly")

list_niveaux.pack(pady=10)

# Bouton pour ouvrir le niveau
bouton = tk.Button(
    frame,
    text="Ouvrir le niveau",
    font=("Courier", 15),
    command=choisir_niveau
)

bouton.pack(pady=15)

frame.pack(expand=tk.YES)

window.mainloop()
