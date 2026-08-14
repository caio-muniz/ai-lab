def crossover(parent1, parent2):
    i = 0
    aux = []
    while i < len(parent1):
        if i < len(parent1) // 2:
            aux.append(parent1[i])
        else:
            aux.append(parent2[i])
        i+=1
    
    son = "".join(aux)
    return son
