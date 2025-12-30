def poser_question(questions):
    global score
    for question in questions:
        questionnaire = question[0]
        print("QUESTION :")
        print(questionnaire)
        choix = question[1]
        for i in range(len(choix)):
            print(f"{i+1}. {choix[i]}")
        reponse_proposal = input("Reponse: ")
        if reponse_proposal.lower() == question[2].lower():
            score += 1
            print("Bonne reponse")
        else:
            print("Mauvaise reponse")

score = 0
questionnaires = (
    ("Quelle est la capitale de la France", ("Marseille", "Nice", "Paris", "Nantes"), "Paris"),
    ("Quelle est la capitale de Cameroun", ("Yaounde", "Douala", "Yamoussoukro", "Abidjan"), "Yaounde"),
    ("Quelle est la capitale de la RDC", ("Goma", "Bukavu", "Kinshasa", "Kisangani", "Lubumbashi"), "Kinshasa"),
    ("Quelle est la capitale du Burundi", ("Bujumbura", "Gitega", "Kigali", "Cibitoke"), "Gitega")
)
# question = questionnaires[0]
# ennonce = question[1]
# print(question[0])
# print(ennonce)
poser_question(questionnaires)

print("Score final", score)