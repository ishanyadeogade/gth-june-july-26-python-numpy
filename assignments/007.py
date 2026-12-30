
import numpy as np

student_marks = np.array([[45, 78, 32, 90, 55, 28, 67, 88, 39, 95, 72, 50]])

print("students who scored 40 or above")
print(student_marks[student_marks>=40])
print("students who scored below 40")
print(student_marks[student_marks<40])
print("number of passed students")
pass_fail_res=np.where(student_marks>=40,"Passed","Failed")
passed_student_count=len(pass_fail_res[pass_fail_res=="Passed"])
print(passed_student_count)
print("number of failed students")
print(len(pass_fail_res[pass_fail_res=="Failed"]))
print(" the class average")
print(np.average(student_marks))
print(" highest and lowest marks")
print("highest marks : ",np.max(student_marks))
print("lowest marks : ",np.min(student_marks))
print("Boolean indexing to extract students scoring above 75")

print(student_marks[student_marks>75])

print("assign grades")
print(
    np.where(student_marks>=90,"Grade A",
                np.where(student_marks>=75,"Grade B",
                         np.where(student_marks>=60,"Grade C",
                                  np.where(student_marks>=40,"Grade D","Fail")
                                  )
                         )
             )
)
print('the percentage of passed students')
print(passed_student_count*100/12)


"""
students who scored 40 or above
[45 78 90 55 67 88 95 72 50]
students who scored below 40
[32 28 39]
number of passed students
9
number of failed students
3
 the class average
61.583333333333336
 highest and lowest marks
highest marks :  95
lowest marks :  28
Boolean indexing to extract students scoring above 75
[78 90 88 95]
assign grades
[['Grade D' 'Grade B' 'Fail' 'Grade A' 'Grade D' 'Fail' 'Grade C'
  'Grade B' 'Fail' 'Grade A' 'Grade C' 'Grade D']]
the percentage of passed students
75.0

"""


"""
Assignment 7: Online Examination Result Processing
Scenario:
An online examination platform stores marks of 12 students. The system must identify passed and failed students and generate performance categories.
Example Input:
[45, 78, 32, 90, 55, 28, 67, 88, 39, 95, 72, 50]
Requirements:
Create a NumPy array containing student marks.
Identify students who scored 40 or above.
Identify students who scored below 40.
Count the number of passed students.
Count the number of failed students.
Calculate the class average.
Find the highest and lowest marks.
Use Boolean indexing to extract students scoring above 75.
Use where() to assign grades:
Marks greater than or equal to 90: Grade A.
Marks greater than or equal to 75: Grade B.
Marks greater than or equal to 60: Grade C.
Marks greater than or equal to 40: Grade D.
Otherwise: Fail.
Calculate the percentage of passed students.


"""
