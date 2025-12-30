# LES COLLECTIONS: LISTES / TUPLES
# Append / Extend / += / Insert

noms = ["Sophie", "Jean", "Martin", "Jean", "Olivier", "Moise", "Virginie"]

# noms_sup = ["Sophie", "Jean", "Martin"]

# noms.append(noms_sup)
# for nom in noms_sup:
#     noms.append(nom)
# noms.extend(noms_sup)
# noms += noms_sup
# noms_famille = ["Olivier", "Moise", "Virginie"]
#
# var = noms_famille + noms

# LES SLICES
# slice_nom = noms
#slice_nom = noms[:] #creation d'une nouvelle liste
# slice_nom = noms[-2:] #Prend les 2 derniers elements
# noms[0] = "Zorobabel"
# print(slice_nom)
# print(noms)

# LES SORTS
# noms.sort() # operation inplace
# noms.sort(reverse=True) # operation inplace mais inverse
# noms_tries = sorted(noms) #nouvelles listes
# print(noms_tries)
# Tri par nombre des caractères
# def tri_longueur_caracteres(nom):
#     return len(nom)
# noms.sort(key=tri_longueur_caracteres, reverse=True)
# print(noms)
# OPERATIONS SUR LES ELEMENTS : min, max, in, sum
ages = [21, 20, 30, 25, 22]
# print(min(ages))
# print(max(ages))
# if 24 in ages:
#     print("Present")
# else:
#     print("Not present")
#
# print(f"La somme des ages {sum(ages)}")

# SWAPER DEUX ELEMENTS DANS LA LISTE
#["Jean", "Sophie", "Martin", "Olivier", "Moise", "Virginie"]
'''t = noms[0]
noms[0] = noms[4]
noms[4] = t
noms[0], noms[4] = noms[4], noms[0] #Atomic method
print(noms)'''

# JOIN: joindre ET SPLIT: separer
'''noms_join = "- ".join(noms)
print(noms_join)
les_noms = noms_join.split("- ")
print(les_noms)'''

# index, find et count
# element_cherche = "Jean"
# nfois = noms.count(element_cherche)
# if nfois > 0:
#     index_occurrence = 0
#     for i in range(nfois):
#         index_occurrence = noms.index(element_cherche, index_occurrence)
#         print(index_occurrence)
#         index_occurrence += 1
#         # index = noms.index(noms[i])
#     # print(nfois)
# if element_cherche in noms :
#     print(noms.index(element_cherche))
# else:
#     print("Aucun")
# print(noms.index("Sophie"))
#
# a = "Jean-Martin-Toto"
# b = "Martin" in a
# print(a)
# print(b)
#
# c = a.find("Toto")
# print(c)

# Comprehensions de listes

# longueur_noms = [len(nom) for nom in noms if len(nom)<3]
# longueur_noms = [len(nom) for nom in noms if "in" in nom]
# longueur_noms = [len(nom) if len(nom) < 6 else 0 for nom in noms]
# nombre_paire = [len(nom) for nom in noms if len(nom) % 2 == 0]
# nombre_paire = [i for i in range(5) if (i//2) * 2 == i]
# nombre_bool = [True if (i//2)*2 == i else False for i in range(5)]
# nombre_boolII = [(i, True if (i//2)*2 == i else False) for i in range(5)]
# print(nombre_boolII)
# LES ANY ET ALL
# a = [False, False, False, True]
# print(any(a))
# print(all(a))
# for nom in noms:
#     if "p" in nom:
#         print(any(nom))
# noms_avec_un_p = ([nom for nom in noms if "in" in nom])
# noms_avec_un_pII = all([True if "in" in nom else False for nom in noms ])
# print(noms_avec_un_pII)

# ANY / ISDIGIT (chaine contient des chiffres)
'''def chaine_avec_chiffres(noms):
    for nombre in noms:
        if nombre.isdigit():
            print("Il y a un nombre: ", nombre)
    else:
        print("Il n'y pas de nombre dedans")

def chaine_avec_chiffres_ii(chaines):
    # for nombre in chaines:
    #     if nombre.isdigit():
    #         return True
    # else:
    #     return False
    return any([n.isdigit() for n in chaines])

nom = input("What is your name? ")
if nom == "":
    print("You didn't enter a name")
elif chaine_avec_chiffres_ii(nom):
    print("You didn't enter a correct name.")
else:
    print(nom)'''

# nom = input("What is your name? ")
# digits = [n.isdigit() for n in nom]
# digits = any([n.isdigit() for n in nom])
# print(digits)

# SENSIBILITE A LA CASE

# def nom_dans_les_noms(nom, names):
#     for n in names:
#         if n.lower() == nom.lower():
#             print(n)
#             return True
#     return False

'''def nom_dans_les_noms(nom, names):
    # return [n for n in names if n.lower() == nom.lower()]
    nom_lowercase = [n.lower() for n in names]
    return nom.lower() in nom_lowercase


print(nom_dans_les_noms("olivier", noms))'''

# def compraison_fichier(tuples):
#     ext = []
#     name = []
#     for t in tuples:
#         ext.append(t[0])
#         name.append(t[1])
#     return ext, name
#
# def recuperation_extension(fichiers, tuples):
#     extension = ""
#     fichier_lower = ""
#     for fichier in fichiers:
#         new_file = fichier.split(".")
#         extension = new_file[-1].lower()
#         fichier_lower = fichier.lower()
#     ex1, name1 = compraison_fichier(tuples)
#     for x in ex1:
#         if x == extension:
#             for y in name1:
#                 if y == extension:
#                     print(fichier_lower, y)

def extraire_extension(nom_fichier):
    nom_fichier_split = nom_fichier.split(".")
    if len(nom_fichier_split) > 1:
        return nom_fichier_split[-1].lower()
    return None

def extraire_definition(extension, definitions):
    for d in definitions:
        if d[0] == extension:
            return d[1]
    return None

fichiers = ["notepad.exe", "mon.fichier.perso.doc", "notes.TXT", "vacances.jpeg", "planning", "data.dat", "machiavelli.pdf"]
# recuperation_extension(fichiers)

definition_extensions = (
    ("doc", "Document Word"),
    ("exe", "Executable"),
    ("txt", "Document Texted File"),
    ("jpeg", "Image JPEG"),
    ("pdf", "Fichier pdf"),
)

def display_all(list, tuple):
    for nom in list:
        ext = extraire_extension(nom)
        definition = extraire_definition(ext, tuple)
        return nom, definition
    return None

print(display_all(fichiers, definition_extensions))
