import csv

# Dictionnaire pour stocker les salaires par département
departements = {}

# 1. Lire le fichier CSV
with open("employes.csv", "r", newline="", encoding="utf-8") as fichier:
    lecteur = csv.DictReader(fichier)

    for ligne in lecteur:
        departement = ligne["departement"]
        salaire = float(ligne["salaire"])

        if departement not in departements:
            departements[departement] = []

        departements[departement].append(salaire)

# 2. Calculer le salaire moyen par département
moyennes = {}

for departement, salaires in departements.items():
    moyenne = sum(salaires) / len(salaires)
    moyennes[departement] = moyenne

# 3. Générer le rapport textuel
with open("rapport.txt", "w", encoding="utf-8") as rapport:
    rapport.write("RAPPORT DES SALAIRES PAR DÉPARTEMENT\n")
    rapport.write("----------------------------------\n")

    for departement, moyenne in moyennes.items():
        rapport.write(f"Département : {departement}\n")
        rapport.write(f"Salaire moyen : {moyenne} FCFA\n\n")

print("Le rapport a été généré dans le fichier rapport.txt")
