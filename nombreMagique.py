import random

def demander_nombre(nb_min, nb_max):
    int_nombre = 0
    while int_nombre == 0:
        nb_magique = input(f"Quel est le nombre magique entre {nb_min} et {nb_max} ? ")
        try:
            int_nombre = int(nb_magique)
        except ValueError:
            print("ERREUR: Vous devez entrer un nombre, Réessayer.")
        else:
            if int_nombre < nb_min or int_nombre > nb_max:
                print(f"AVERTISSEMENT: le nombre entré doit etre entre {nb_min} et {nb_max} , Réessayer.")
                int_nombre = 0
    return int_nombre

NOMBRE_MIN = 1
NOMBRE_MAX = 10
NOMBRE_MAGIQUE = random.randint(NOMBRE_MIN, NOMBRE_MAX)
NB_VIES = 4

nombre = 0
vies = NB_VIES
"""while not nombre == NOMBRE_MAGIQUE and vies > 0:
    print("Vous avez encore " + str(vies) + " tentative(s)")
    # vies = vies - 1
    nombre = demander_nombre(NOMBRE_MIN, NOMBRE_MAX)
    if NOMBRE_MIN < nombre > NOMBRE_MAX:
        print(f"Entrer entre {NOMBRE_MIN} et {NOMBRE_MAX}")
    elif nombre == NOMBRE_MAGIQUE:
        print("Bravo vous avez trouvé")
        print("Le nombre magique est ", nombre)
    elif nombre > NOMBRE_MAGIQUE:
        print("Le nombre magique est plus petit")
        vies -= 1
    else:
        print("Le nombre magique est plus grand")
        vies -= 1
if vies == 0:
    print(f"Vous avez perdu, le nombre etait {NOMBRE_MAGIQUE}")"""
gagne = False
for i in range(0, NB_VIES):
    vies = NB_VIES-i
    print(f"Vous avez encore ({vies}) tentative(s)")
    nombre = demander_nombre(NOMBRE_MIN, NOMBRE_MAX)
    if NOMBRE_MIN < nombre > NOMBRE_MAX:
        print(f"Entrer entre {NOMBRE_MIN} et {NOMBRE_MAX}")
    elif nombre == NOMBRE_MAGIQUE:
        print("Bravo vous avez trouvé")
        print("Le nombre magique est ", nombre)
        gagne = True
        break
    elif nombre > NOMBRE_MAGIQUE:
        print("Le nombre magique est plus petit")
    else:
        print("Le nombre magique est plus grand")
if not gagne:
    print(f"Vous avez perdu, le nombre etait {NOMBRE_MAGIQUE}")