import random

NOMBRE_MIN = 1
NOMBRE_MAX = 10
NB_QUESTIONS = 4

def poser_question():
    nombre1 = random.randint(NOMBRE_MIN, NOMBRE_MAX)
    nombre2 = random.randint(NOMBRE_MIN, NOMBRE_MAX)
    o = random.randint(0, 1)
    if o == 0:
        vraiReponse = nombre1 + nombre2
        proposition = input(f"L'addition entre {nombre1} et {nombre2} : ")
    else:
        vraiReponse = nombre1 * nombre2
        proposition = input(f"Multiplication entre {nombre1} et {nombre2} : ")

    proposition_int = int(proposition)
    if proposition_int == vraiReponse:
        return True
    return False

def afficher_moyenne(nb_question, point):
    moyenne = nb_question / 2
    if point == nb_question:
        print("Excellent!")
    elif point == 0:
        print("Révisez vos maths!")
    elif point == moyenne:
        print("Vous avez la moyenne")
    elif point > moyenne:
        print("Pas mal")
    else :
        print("Peut faire mieux")

level = int(input("Entrer le niveau de questions entre niveau 1, 2 ou 3: "))
if level == 1:
    NOMBRE_MAX = 25
    NB_QUESTIONS = 10
elif level == 2:
    NOMBRE_MAX = 50
    NB_QUESTIONS = 15
elif level == 3:
    NOMBRE_MAX = 75
    NB_QUESTIONS = 20
else:
    print("Le niveau de questions n'existe pas")
    level = int(input("Entrer le niveau de questions entre niveau 1, 2 ou 3: "))

nb_points = 0
for i in range(NB_QUESTIONS):
    print(f"Question n°{i+1} sur {NB_QUESTIONS} :")
    correct = poser_question()
    if correct:
        nb_points += 1
        print("Réponse correcte")
    else:
        print("Réponse incorrecte")
    print("")

print(f"Vous avez {nb_points} / {NB_QUESTIONS}.")
afficher_moyenne(NB_QUESTIONS, nb_points)