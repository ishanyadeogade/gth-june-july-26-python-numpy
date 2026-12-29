import numpy as np
transactions = np.array([
    [5000,3000,7000],
    [2000,4000,6000],
    [8000,5000,3000]
])

print("total transaction amount of each customer using row-wise operations")

print(np.sum(transactions,axis=1))

print("total transaction amount for each day using column-wise operations")
print(np.sum(transactions,axis=0))

print("sum of left diagonal elements")
print(sum(np.diagonal(transactions)))

print("sum of right diagonal elements")
sum=0
i=0
while i<3:
    j=0
    while j<3:
        if (i+j)==2:
            sum=sum+transactions[i][j]
        j+=1
    i+=1

print(sum)

print("Find the maximum and minimum transaction amount")
print("maximum : ",np.max(transactions))
print("minimum : ",np.min(transactions))

print("second row using indexing")
print(transactions[1])

print("second column using slicing")
print(transactions[:,1])

print("first two rows and first two columns")
print(transactions[0:2,0:2])

print("matrix into a 1D array")
print(transactions.flatten())


"""

total transaction amount of each customer using row-wise operations
[15000 12000 16000]
total transaction amount for each day using column-wise operations
[15000 12000 16000]
sum of left diagonal elements
12000
sum of right diagonal elements
19000
Find the maximum and minimum transaction amount
maximum :  8000
minimum :  2000
second row using indexing
[2000 4000 6000]
second column using slicing
[3000 4000 5000]
first two rows and first two columns
[[5000 3000]
 [2000 4000]]
matrix into a 1D array
[5000 3000 7000 2000 4000 6000 8000 5000 3000]

"""






"""
Assignment 5: Matrix Operations – Banking Transaction Analysis
Scenario:
A bank maintains transaction records of three customers across three consecutive days.
Example Input:
TRANSACTION MATRIX (₹)
Customer
Day 1
Day 2
Day 3
Customer 1
5000
3000
7000
Customer 2
2000
4000
6000
Customer 3
8000
5000
3000

Requirements:
Create a 3 × 3 NumPy matrix.
Calculate the total transaction amount of each customer using row-wise operations.
Calculate the total transaction amount for each day using column-wise operations.
Calculate the sum of left diagonal elements.
Calculate the sum of right diagonal elements.
Find the maximum and minimum transaction amount.
Extract the second row using indexing.
Extract the second column using slicing.
Extract the first two rows and first two columns.
Reshape the matrix into a 1D array using flatten().


"""
