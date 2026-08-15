from population import createPopulation
from fitness import fitScore
from crossover import crossover
from mutation import mutation

genes = ["A", "B", "C", "D", "E"]
ideal = "ABCDEABCDE"

aux = createPopulation(10, 10, genes)
generation = 0
melhorGlobal = ""
melhorGlobalScore = -1

while generation < 100:
    population = []
    for ind in aux:
        population.append((ind, fitScore(ideal, ind)))

    bestScore = -1
    pai1 = ""

    for indv in population:
        if bestScore < indv[1]:
            bestScore = indv[1]
            pai1 = indv[0]

    print(f"Geração {generation}")
    print(f"Melhor individuo: {pai1} {bestScore}")

    if bestScore > melhorGlobalScore:
        melhorGlobal = pai1
        melhorGlobalScore = bestScore

    print(f"Melhor Global: {melhorGlobal} {melhorGlobalScore}")

    bestScore = -1
    pai2= ""

    for indv in population:
        if bestScore < indv[1] and indv[0] != pai1:
            bestScore = indv[1]
            pai2 = indv[0]

    filhos = []
    filhos.append(pai1)

    i = 0
    while i < len(population) - 1:
        filho = crossover(pai1, pai2)
        filho = mutation(filho, genes)
        filhos.append(filho)
        i += 1
    
    aux = filhos
    generation += 1

