from population import createPopulation
from fitness import fitScore
from crossover import crossover
from mutation import mutation


#  DADOS
genes = ["A", "B", "C", "D", "E"]
ideal = "ABCDEABCDE"
mutationRate = 0.1
genSize = 60


generation = 0
aux = createPopulation(5, 10, genes)
melhorGlobal = ""
melhorGlobalScore = -1

while generation < genSize:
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

    if len(pai2) == 0:
        pai2 = pai1

    filhos = []
    filhos.append(pai1)

    i = 0
    while i < len(population) - 1:
        print(len(pai1), len(pai2), pai1, pai2)
        filho = crossover(pai1, pai2)
        filho = mutation(filho, genes, mutationRate)
        filhos.append(filho)
        i += 1
    
    aux = filhos
    generation += 1

