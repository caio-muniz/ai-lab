from population import createPopulation
from fitness import fitScore
from crossover import crossover
from mutation import mutation

genes = ["A", "B", "C", "D", "E"]
ideal = "ABCDEABCDE"

aux = createPopulation(10, 10, genes)
population0 = []

for ind in aux:
    population0.append((ind, fitScore(ideal, ind)))

bestScore = -1
pai1 = ""

for indv in population0:
    if bestScore < indv[1]:
        bestScore = indv[1]
        pai1 = indv[0]

bestScore = -1
pai2= ""

for indv in population0:
    if bestScore < indv[1] and indv[0] != pai1:
        bestScore = indv[1]
        pai2 = indv[0]

print(pai1, pai2)

filhos = []

i = 0
while i < len(population0):
    filho = crossover(pai1, pai2)
    filho = mutation(filho, genes)
    filhos.append(filho)
    i += 1

i = 1
for an in filhos:
    print(f"filho {i}: {an}")
    i += 1

