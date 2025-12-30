def afficher(phones):
    print(f"--- LISTE DES TELEPHONES ({len(phones)}) ---")
    if len(phones) == 0:
        print("Vous n'avez pas les phones dans la liste.")
    for phone in phones:
        print(phone)
    print()
    print("Premier ajout:", phones[0])
    print("Dernier ajout:", phones[len(phones) - 1])

def phone_exist(phone, phones):
    for e in phones:
        if e == phone:
            return True
    return False

def ajouter(phones):
    for phone in phones:
        phone = input("Telephone a ajouter dans la liste: ")
        if phone == "":
            break
        if phone_exist(phone, phones):
            print("ERREUR: Le telephone existe")
        else:
            phones.append(phone)


phonesTuples = ("Samsung S24", "Samsung S9 plus", "Samsung A70", "Samsung A20")
phonesList = ["Samsung S24", "Samsung S9 plus", "Samsung A70", "Samsung A20"]
# phonesTuples = ()
ajouter(phonesList)
afficher(phonesList)