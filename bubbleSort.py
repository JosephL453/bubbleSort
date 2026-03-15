myList = [5,3,10,4,2,0]

# for i in range(0, len(myList)):
#     for j in range(i, len(myList)):
#         if (myList[j]<myList[i]):
#             myList[i],myList[j] = myList[j],myList[i]

# print(myList)

for i in range(0, len(myList)):
    min = 10000000
    min_location = -1
    for j in range(i, len(myList)):
        if (myList[j] < min):
            min_location = j
            min = myList[j]
            myList[i],myList[j] = myList[j],myList[i]

print(myList)