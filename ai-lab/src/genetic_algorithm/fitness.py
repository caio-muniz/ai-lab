def fitScore(ideal, pop):
    cont = 0
    i = 0

    while i < len(ideal):
        if ideal[i] == pop[i]:
            cont += 1
        i += 1

    return cont
