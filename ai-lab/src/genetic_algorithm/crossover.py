import random

def crossover(parent1, parent2):
    i = 0
    aux = []
    cutPoint = random.randint(1, len(parent1) - 1)
    while i < len(parent1):
        if i < cutPoint:
            aux.append(parent1[i])
        else:
            aux.append(parent2[i])
        i+=1
    
    son = "".join(aux)
    return son
