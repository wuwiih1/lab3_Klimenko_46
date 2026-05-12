prual = list(map(int, input().split()))
subsetOfPrual = []
def generateSubsetOfPrual(i, subset):
    if i == len(prual):
        subsetOfPrual.append(tuple(subset)) 
        return
    generateSubsetOfPrual(i + 1, subset)
    generateSubsetOfPrual(i + 1, subset + [prual[i]])

generateSubsetOfPrual(0, [])

unique_subsets = list(dict.fromkeys(subsetOfPrual))
result = sorted([list(item) for item in unique_subsets if len(item) > 0], key=lambda x: (len(x), x))

print(result)
