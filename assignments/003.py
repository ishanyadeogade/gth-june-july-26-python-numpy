import numpy as np

sales = np.array([12000, 15000, 18000, 9000, 22000, 25000, 14000])

print("total sales for seven days")
print(np.sum(sales))
print("average daily sales")
avg_salary=np.average(sales)
print(avg_salary)
print("Find the highest and lowest sales")
print("Highest : ",np.max(sales))
print("Lowest : ",np.min(sales))
print("days when sales were greater than ₹15,000")
print( sales[sales>15000])
print("days when sales were below average")
print(sales[sales<avg_salary])
print("sales by 15% to simulate projected sales")
print(sales*1.15)

print(np.where(sales>20000,"Excellent",np.where(sales>=10000,"Average","Poor")))
print("Highet and Lowest sal difference : ",np.max(sales)-np.min(sales))
print(np.arange(1,8))

"""
total sales for seven days
115000
average daily sales
16428.571428571428
Find the highest and lowest sales
Highest :  25000
Lowest :  9000
days when sales were greater than ₹15,000
[18000 22000 25000]
days when sales were below average
[12000 15000  9000 14000]
sales by 15% to simulate projected sales
[13800. 17250. 20700. 10350. 25300. 28750. 16100.]
['Average' 'Average' 'Average' 'Poor' 'Excellent' 'Excellent' 'Average']
Highet and Lowest sal difference :  16000
[1 2 3 4 5 6 7]

"""









"""

Assignment 3: E-Commerce Sales Analysis
Scenario:
An e-commerce company wants to analyze its daily sales for seven days.
Example Input:
DAILY SALES (₹)
[12000, 15000, 18000, 9000, 22000, 25000, 14000]
Requirements:
Create an array using NumPy.
Calculate total sales for seven days.
Calculate average daily sales.
Find the highest and lowest sales.
Identify days when sales were greater than ₹15,000.
Identify days when sales were below average.
Increase sales by 15% to simulate projected sales.
Use where() to classify sales:
Sales greater than ₹20,000: Excellent.
Sales between ₹10,000 and ₹20,000: Average.
Otherwise: Poor.
Create an array using arange() representing day numbers from 1 to 7.
Find the difference between the highest and lowest sales.


"""
