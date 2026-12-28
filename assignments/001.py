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

print("average marks of each student.")
print(np.average(arr,axis=1))

print("highest and lowest marks in the entire matrix")
print("highest marks")
print(np.max(arr))

print("lowest marks")
print(np.min(arr))

print("average marks of each subject")
print(np.average(arr,axis=0))

print("students who scored more than 80 in all subjects")
result = np.all(arr>80,axis=1)  # axis 1 shows horizontal # all function will check whole row marks are >80 are not
i=0
for r in result:
    if r==True:
        print(arr[i])
    i+=1

print("students whose total marks are greater than 240")
total_marks_result = np.sum(arr,axis=1)
i=0
for total_marks in total_marks_result:
    if(total_marks>240):
        print(arr[i])
    i+=1

print("shape, dimension, size, and data type of the array")
print("shape :",np.shape(arr))
print("dimension :",arr.ndim)
print("size :",arr.size)
print("date type :",arr.dtype)

"""

number of students : 5
number of subjects : 3
[[0 0 0]
 [0 0 0]
 [0 0 0]
 [0 0 0]
 [0 0 0]]
subject marks for student  1
subject  1  :  30
subject  2  :  40
subject  3  :  50
subject marks for student  2
subject  1  :  40
subject  2  :  50
subject  3  :  60
subject marks for student  3
subject  1  :  50
subject  2  :  60
subject  3  :  70
subject marks for student  4
subject  1  :  90
subject  2  :  90
subject  3  :  90
subject marks for student  5
subject  1  :  90
subject  2  :  100
subject  3  :  80
[[ 30  40  50]
 [ 40  50  60]
 [ 50  60  70]
 [ 90  90  90]
 [ 90 100  80]]
total marks obtained by each student
[120 150 180 270 270]
average marks of each student.
[40. 50. 60. 90. 90.]
highest and lowest marks in the entire matrix
highest marks
100
lowest marks
30
average marks of each subject
[60. 68. 70.]
students who scored more than 80 in all subjects
[90 90 90]
students whose total marks are greater than 240
[90 90 90]
[ 90 100  80]
shape, dimension, size, and data type of the array
shape : (5, 3)
dimension : 2
size : 15
date type : int64
"""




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
