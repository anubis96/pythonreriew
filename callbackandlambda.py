
# def multplication(a, b):
#     return a * b
# def addition(a, b):
#     return a + b

def table_operator(n, operator_str, operation_cbk):
    for i in range(1, 10):
        print(f"5 {operator_str} {i} =", operation_cbk(n, i))

# table_operator(5,"*", multplication)
# print()
# table_operator(5,"+", addition)

# table_operator(5,"*", lambda a, b: a * b)
# print()
# table_operator(5,"-", lambda a, b: a - b)

def addition(*nombres):
    resultat = 0
    for nombre in nombres:
        resultat += nombre
    return resultat

print(addition(1, 2, 3))