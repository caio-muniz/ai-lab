import random

genes = ["A", "B", "C", "D", "E"]
population = []

i = 0
while i < 20:
    j = 0
    aux = []
    while j < 10:
        aux.append(random.choice(genes))
        j+=1
    frase = "".join(aux)
    population.append(frase)
    i += 1    

i = 1
for indv in population:
    print(f"individuo {i}: {indv}")
    i+=1