
import numpy as np

no_of_patients = int(input("Enter the number of patients : "))
patients = [""]*no_of_patients

for i in range(no_of_patients):
    patients[i]=input("Enter Patient "+str(i+1)+" Name : ")

no_of_parameter=int(input("Enter the number of health parameters : "))
health_parameters=[""]*no_of_parameter
for i in range(no_of_parameter):
    health_parameters[i]=input("Enter Parameter "+str(i+1)+" Name : ")


health_data = np.array([[
    no_of_patients,no_of_parameter
]])

i = 0
while i < no_of_patients:
    print("Enter data for ",patients[i])
    j=0
    while j<no_of_parameter:
        patients[i][j]=input("Enter "+health_parameters[j]+" : ")
        j+=1
    i+=1

print("health data of the third patient")
print(health_data[2])

print("heart rate of all patients")
print(health_data[:,0])

print("SpO2 values of all patients")
print(health_data[:,2])

print("patients having heart rate is greater than 100.")

res=health_data[:,0]
print(res[res>100])
print("patients whose oxygen level is below 95")
res=health_data[:,2]
print(res[res>95])
print("patients whose heart rate is greater than 100 and oxygen level is below 95")












"""
Assignment 4: Hospital Patient Health Monitoring
Scenario:
A hospital wants to monitor the health parameters of five patients. Each patient has four recorded health parameters: heart rate, body temperature, oxygen level, and blood pressure (systolic).
Example Input:
PATIENT HEALTH DATA
Patient
Heart Rate
Temperature (°C)
SpO2 (%)
Systolic BP
P1
75
37
98
120
P2
110
39
92
150
P3
85
36
97
125
P4
120
40
89
160
P5
70
37
99
115

Requirements:
Create a 2D NumPy array for patient health records.
Display the health data of the third patient.
Display the heart rate of all patients.
Display the SpO2 values of all patients.
Identify patients whose heart rate is greater than 100.
Identify patients whose oxygen level is below 95.
Use multiple conditions to identify patients whose heart rate is greater than 100 and oxygen level is below 95.
Calculate the average heart rate.
Find the maximum body temperature.
Use where() to classify oxygen levels:
Below 90: Critical.
90 to below 95: Warning.
95 or above: Normal.
Note: This is an educational data-analysis exercise, not a medical diagnostic system.


"""
