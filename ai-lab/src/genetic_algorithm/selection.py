import random

def bestIndv(ideal, *indiduos):
    bestscore = 0
    bestInd = indiduos[0]

    for indv in indiduos:
        atualScore = fitScore(ideal, indv)

        if atualScore > bestscore:
            bestscore = atualScore
            bestInd = indv

    return bestInd

def rouletteSelection(population):
    opcoes = []
    pesos = []

    for indv in population:
        opcoes.append(indv[0])
        pesos.append(indv[1])    
    
    resultado = random.choices(opcoes, weights=pesos, k=1)[0]

    return resultado



    
