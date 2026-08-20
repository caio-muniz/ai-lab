from population import createPopulation
from fitness import fitScore
from crossover import crossover
from mutation import mutation
from selection import rouletteSelection

#  DADOS
genes = ["A", "B", "C", "D", "E"]
ideal = "ABCDEABCDE"
mutationRate = 0.1
genSize = 10

fitnessHistory = []
generationBestHistoty = []


z=0
limit = 10

while z < limit: 
    generation = 0
    g = []
    aux = createPopulation(50, 10, genes)
    melhorGlobal = ""
    melhorGlobalScore = -1
    generationBest = None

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

        if melhorGlobalScore == len(ideal) and generationBest is None:
            generationBest = generation


        filhos = []
        filhos.append(pai1)

        i = 0
        while i < len(population) - 1:
            pai1 = rouletteSelection(population)
            pai2 = rouletteSelection(population)
            filho = crossover(pai1, pai2)
            filho = mutation(filho, genes, mutationRate)
            filhos.append(filho)
            i += 1

        fitnessHistory.append(bestScore)

        aux = filhos
        g.append(generation)
        generation += 1
        
    
    if generationBest is not None:
        print(f"Solução encontrada na geração: {generationBest}")
        generationBestHistoty.append(generationBest)
    else:
        print("Solução perfeita não encontrada.")
        generationBestHistoty.append(None)
        
    z+=1



print("\n================================")
print("RESULTADO")
print("================================")
print(f"Melhor indivíduo: {melhorGlobal}")
print(f"Fitness: {melhorGlobalScore}") 

print(f"Geração que o fit 10 foi encontrado: {generationBestHistoty}")

media = sum(x for x in generationBestHistoty if x is not None)/ len(generationBestHistoty)

print(f"Media de gerações: {media}")

if media == 0:
    print("Menor numero de gerações: nao encontrado")
    print("Maior numero de gerações: nao encontrado")
else:
    print(f"Menor numero de gerações: {min(x for x in generationBestHistoty if x is not None)}")
    print(f"Menor numero de gerações: {max(x for x in generationBestHistoty if x is not None)}")

