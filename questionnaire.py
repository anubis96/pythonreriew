
def poser_question(question, prop1, prop2, prop3, prop4, reponse):
    global score
    print("QUESTION :")
    print(question)
    print("(a)",prop1)
    print("(b)",prop2)
    print("(c)",prop3)
    print("(d)",prop4)
    reponse_proposal = input("Reponse: ")
    if reponse_proposal == reponse:
        score += 1
        print("Bonne reponse")
    else:
        print("Mauvaise reponse")

score = 0
poser_question("Quelle est la capitale de la France", "Marseille", "Nice", "Paris", "Nantes", "c" )
poser_question("Quelle est la capitale de Cameroun", "Yaounde", " Douala", "Yamoussoukro", "Abidjan", "a")
poser_question("Quelle est la capitale de la RDC", "Goma", "Kinshasa", "Kisangani", "Lubumbashi", "b")
poser_question("Quelle est la capitale du Burundi", "Bujumbura", "Gitega", "Kigali", "Cibitoke", "b")

print("Score final", score)