import numpy

emp_count = int(input("Enter the number of employee : "))
emp_sal_arr = numpy.full((emp_count),0)

# getting salaries input from user
for i in range(0,emp_count):
    emp_sal_arr[i]=int(input("Employee "+str(i+1)+" Salary : "))  # input function accept only 1 argument unlike print

print("total salary expenditure")
print(numpy.sum(emp_sal_arr))

print("maximum and minimum salary")
print("maximum : ",numpy.max(emp_sal_arr))
print("minimum : ",numpy.min(emp_sal_arr))

print("average salary")
print(numpy.average(emp_sal_arr))

print("employees earning more than ₹40,000")
print(emp_sal_arr[emp_sal_arr>40000])
print("employees earning more than ₹30,000")
print(emp_sal_arr[emp_sal_arr<30000])

print("Increased employee's salary by 10%.")
emp_sal_arr_new =emp_sal_arr*1.1  # here 1 as 100% now increased by 10% means 1.1 decrese by 10% means 0.9
print(emp_sal_arr_new)
print(numpy.where(emp_sal_arr_new,emp_sal_arr_new>=50000,"High Salary","Normal Salary"))



"""Create a new array containing salaries after increment.
Use where() to classify employees:
Salary greater than or equal to ₹50,000: High Salary.
Otherwise: Normal Salary.
Display the first five and last three employee salaries using slicing."""

"""
Assignment 2: Employee Salary Management System
Scenario:
A company wants to analyze employee salaries using NumPy. The company maintains salary records of 10 employees.
Example Input:
EMPLOYEE SALARIES (IN ₹)
[25000, 30000, 45000, 50000, 22000, 60000, 35000, 75000, 28000, 90000]
Requirements:
Create a NumPy array containing employee salaries.
Calculate the total salary expenditure.
Find the maximum and minimum salary.
Calculate the average salary.
Identify employees earning more than ₹40,000.
Identify employees earning less than ₹30,000.
Increase every employee's salary by 10%.
Create a new array containing salaries after increment.
Use where() to classify employees:
Salary greater than or equal to ₹50,000: High Salary.
Otherwise: Normal Salary.
Display the first five and last three employee salaries using slicing.


"""
