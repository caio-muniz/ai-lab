import random

def mutation(individual, genes, mutationRate):
    if random.random() < mutationRate:
        mutGene = random.randint(0, len(individual) - 1)
        aux = []
        i = 0

        while i < len(individual):
            if i == mutGene:
                aux.append(random.choice(genes))
            else:
                aux.append(individual[i])
            i += 1
            
        mutant = "".join(aux)
        return mutant
    else:
        return individual

