# Exercice 02 : classer avec des conditions

# Partie 1 : la température
for temperature in [-3, 0, 15, 31]:
    if temperature < 0:
        categorie = "gel"
    elif temperature < 15:
        categorie = "froid"
    elif temperature < 25:
        categorie = "doux"
    else:
        categorie = "chaud"
    print(f"{temperature} °C : {categorie}")

# Partie 2 : l'année bissextile
for annee in [2024, 1900, 2000]:
    divisible_par_4 = annee % 4 == 0
    divisible_par_100 = annee % 100 == 0
    divisible_par_400 = annee % 400 == 0

    if (divisible_par_4 and not divisible_par_100) or divisible_par_400:
        print(f"{annee} : bissextile")
    else:
        print(f"{annee} : non bissextile")
