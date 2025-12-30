def ask_old(nom_personne):
    age_prochain = 0
    while age_prochain == 0:
        age_int = input(nom_personne + " Please enter your age: ")
        try:
            age_prochain = int(age_int)
        except ValueError:
            print("Votre age n'est pas un nombre")
            sortir = input("Voulez quittez ? 'y' pour 'n' pour continuer: ")
            if sortir == "y":
                return None
        # else:
        #     print("Nom " + nom_personne)
        #     print("Votre age " + str(age_int) + " est " + str(age_prochain) + " ans")
    return age_prochain

def ask_size():
    taille = input("Votre taille ? ")
    return float(taille)

def ask_name():
    nom_def = ""
    while nom_def == "":
        nom_def = input("Entre votre nom: ")
    return nom_def

def display_data(age, name, taille=0.0):
    print("Nom " + name)
    if age == 17:
        print("Age 17")
    elif age == 18:
        print("Vous etes deja majeur")
    elif age > 60 and age <= 120 :
        print("Vous Senior")
    if age < 10:
        print("Vous etes un enfant")
    elif age >= 18:
        print("Vous etes deja majeur")
    else:
        print("Vous etes un mythe")
    print("Votre age " + str(age) + " vous aurez " + str(age + 1) + " ans l'annee prochaine")
    if not taille == 0.0:
        print("Votre taille " + str(taille))

# name = "Personne"
#
# nombre = input("Entrer le nombre des personnes: ")
# nombre_int = int(nombre)
#
# for i in range(0, nombre_int):
#     age = ask_old(name+"-"+str(i))
#     taille = ask_size()
#     display_data(age, name, taille)

