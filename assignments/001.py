
import numpy as np

no_of_students = int(input("number of students : "))
no_of_subject = int(input("number of subjects : "))
arr = np.full((no_of_students,no_of_subject),0)
print(arr)

i=0
while i<no_of_students:
    print("subject marks for student ",i+1)
    j=0
    while j<no_of_subject:
        print("subject ",j+1," : ",end=" ")
        arr[i][j]=int(input())
        j+=1
    i+=1

print(arr)

print("total marks obtained by each student")
print(np.sum(arr,axis=1))

"""
Assignment 1: Student Marks Analysis System
Scenario:
A college wants to develop a student marks analysis system using NumPy. The system stores marks of 5 students across 3 subjects: Java, Python, and SQL.
Example Input:
STUDENT MARKS
Student
Java
Python
SQL
Student 1
78
85
90
Student 2
65
72
80
Student 3
90
88
95
Student 4
45
55
60
Student 5
82
76
89

Requirements:
Create a 2D NumPy array to store student marks.
Calculate the total marks obtained by each student.
Calculate the average marks of each student.
Find the highest and lowest marks in the entire matrix.
Calculate the average marks of each subject.
Identify students who scored more than 80 in all subjects.
Find students whose total marks are greater than 240.
Display the shape, dimension, size, and data type of the array.
Expected Output Example:
Student 1 Total: 253
Student 2 Total: 217
Student 3 Total: 273
Student 4 Total: 160
Student 5 Total: 247
Highest Marks: 95
Lowest Marks: 45


"""
