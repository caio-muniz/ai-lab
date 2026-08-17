import random

def createPopulation(popSize, genSize, genes):
    population = []
    i = 0
    while i < popSize:
        j = 0
        aux = []
        while j < genSize:
            aux.append(random.choice(genes))
            j+=1
        frase = "".join(aux)
        population.append(frase)
        i += 1

    return population 
