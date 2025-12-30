# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
"""personnes = {'nom': 'Melanie', 'age':25, 'taille':1.6}
print(f"Type: {type(personnes)}")
print(f"Contenus: {personnes}")
personnes['metier'] = "developpeur"
print(personnes)
print()
print(f"Longueur {len(personnes)}")
print(personnes['age'])

achats = ['oignons', 'sucre']
personnes['achats'] = achats
print(personnes)
# achatsapend = personnes['achats'].append('Mayo')
# achats.append('Mayonnaise')
personnes['achats'].append('Mayonnaise')
# del personnes['achats'][0]
print(personnes)
for i in personnes:
    print(f"{i} : {personnes[i]}")
    for j in personnes['achats']:
        print(f"achats in j : {j}")
    # for j in personnes[i]['achats']:
    #     print(j)
"""
personnesII = {
    "Bonheur": (15, 1.59),
    "Divine": (16, 1.55),
    "Julienne": (19, 1.65),
    "Mireille": (24, 1.60)
}
print("*** TRIALLE PAR PERSONNE ***")
def persodict(nom, personne_dict):
    for perso in personne_dict:
        if nom in perso:
            return personne_dict
    return None
une = personnesII.get("ireille")
if not une:
    print("La cle passee n'existe pas")
else:
    print(une)
# try:
#     une = personnesII["Mireille"]
#     print(une)
# except KeyError:
#     print("La cle passee n'existe pas")


infos = persodict("Julienne", personnesII)
print(infos)