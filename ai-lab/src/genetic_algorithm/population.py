import random

def createPopulation(genes):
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

    return population 
