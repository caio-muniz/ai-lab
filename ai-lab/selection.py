def bestIndv(ideal, *indiduos):
    bestscore = 0
    bestInd = indiduos[0]

    for indv in indiduos:
        atualScore = fitScore(ideal, indv)

        if atualScore > bestscore:
            bestscore = atualScore
            bestInd = indv

    return bestInd
