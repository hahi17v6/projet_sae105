import pandas as pd

from Niveau0 import niveau0_avec_pd

mouvement = niveau0_avec_pd()

# pour changer le format de la date
mouvement["DATEMVT"] = pd.to_datetime(mouvement["DATEMVT"], format="%d/%m:%y")

# créer une colonne appellée jour avec le nom du jour de la semaine
mouvement["jour"] = mouvement["DATEMVT"].dt.day_name()

# Garder les lignes qui respecte les conditions suiventes
mouvement = mouvement[(mouvement["SERVICE"] != -1) & (mouvement["QUANTITE"] != 0)]

# combien de fois apparait chaque service, classer de + au - , garder les 4 premier, numéroté de 1 à 4
quatres_services_pricipaux = mouvement["SERVICE"].value_counts().head(4).index

# True si les 4 1er services sont dans la liste
quatres_1er_services = mouvement[mouvement["SERVICE"].isin(quatres_services_pricipaux)]



