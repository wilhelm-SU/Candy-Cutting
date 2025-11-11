import math

#Programming Project 2
#Jadon Wilhelm

def CandyNames(nameOne, nameTwo, nameThree):
    return [nameOne, nameTwo, nameThree]

def CandyAmount(amountOne, amountTwo, amountThree):
    return [amountOne, amountTwo, amountThree]

def CandyRank(rankOne, rankTwo, rankThree):
    return [rankOne, rankTwo, rankThree]
    
#[3, 2, 2]
#[8, 10, 5]

"""
I chose Dynamic programming algorithm because the problem at hand seemed very
reminiscent of rod cutting, the only difference being the amount, which is similar to cut length,
is not incrimenting by 1, meaning two of the same amounts could have different lengths.
But like rod cutting, there is a finite combination of candies, and only one that results in
the optimal solution.
"""
def DynamicCandy(maxCandyLim, amountList, rankList):
    bestCandyValue = [0]*(maxCandyLim+1)
    
    for j in range(len(amountList)):
        best = -math.inf
        
        for i in range(maxCandyLim, amountList[j] - 1, -1):
            best = max(bestCandyValue[i], rankList[j] + bestCandyValue[i - amountList[j]])
            bestCandyValue[i] = best
    
    return bestCandyValue[maxCandyLim]

"""
I decided to use greedy algorithm for this one because you no longer need to eat the whole pile.
The entire reason someone would use rod cutting was when they had fixed lengths to fixed values,
But, since we can average the value per single candy, we can just focus on highest value and take
from it until the amount runs out, then on to next highest value, etc. This uses the stay ahead argument.
"""
def GreedyCandy(maxCandyLim, amountList, rankList):
    candyAverage = [0]*len(amountList)
    
    for i in range(len(amountList)):
        average = rankList[i] / amountList[i]
        candyAverage[i] = [average, amountList[i]]

    for i in range(1, len(candyAverage)):
        current = candyAverage[i]  
        j = i - 1
       
        while j >= 0 and candyAverage[j][0] < current[0]:  
            candyAverage[j + 1] = candyAverage[j]
            j -= 1
                
        candyAverage[j + 1] = current

    maxValue = 0
    p = 0
    currentCandyEaten = 0
    totalCandyEaten = 0
    while maxCandyLim > totalCandyEaten:
        maxValue = maxValue + candyAverage[p][0]
        currentCandyEaten+=1
        totalCandyEaten+=1
        if currentCandyEaten == candyAverage[p][1]:
            p+=1
            currentCandyEaten = 0

    return maxValue
                        
if __name__ == "__main__":

    names = CandyNames("Skittles", "WatermelonSourPatchKids", "HersheyChocolate")
    #you can change max candyLimit, the amounts, and ranks here
    maxCandyLimit = 4
    amount = CandyAmount(3, 2, 2)
    rank = CandyRank(8, 10, 5)

    print(names)
    print(amount)
    print(rank)

    result = DynamicCandy(maxCandyLimit, amount, rank)
    result2 = GreedyCandy(maxCandyLimit, amount, rank)
    
    print(result)
    print(result2)
