
import numpy as np

no_of_patients = int(input("Enter the number of patients : "))
patients = [""]*no_of_patients

for i in range(no_of_patients):
    patients[i]=input("Enter Patient "+str(i+1)+" Name : ")

no_of_parameter=int(input("Enter the number of health parameters : "))
health_parameters=[""]*no_of_parameter
for i in range(no_of_parameter):
    health_parameters[i]=input("Enter Parameter "+str(i+1)+" Name : ")


health_data = np.full((no_of_patients,no_of_parameter),0)

i = 0
while i < no_of_patients:
    print("Enter data for ",patients[i])
    j=0
    while j<no_of_parameter:
        health_data[i][j]=input("Enter "+str(health_parameters[j])+" : ")
        j+=1
    i+=1

print("health data of the third patient")
print(health_data[2])

print("heart rate of all patients")
print(health_data[:,0])

print("SpO2 values of all patients")
print(health_data[:,2])

print("patients having heart rate is greater than 100.")
res_heart_rate=health_data[:,0]
print(res_heart_rate[res_heart_rate>100])
print("patients whose oxygen level is below 95")
res_oxygen_level=health_data[:,2]
print(res_oxygen_level[res_oxygen_level>95])
print("patients whose heart rate is greater than 100 and oxygen level is below 95")
res=np.where( res_heart_rate & res_oxygen_level )
print(res)
print(health_data[res])

print("average heart rate")
print(np.average(health_data[:,0]))

print("maximum body temperature")
print(np.max(health_data[:,1]))


print("classify oxygen levels")
oxygen_level=health_data[:,2]
print(np.where(oxygen_level>=95,"Normal",np.where( (oxygen_level<=95) & (oxygen_level>=90),"Warning","Critical")))

"""
Enter the number of patients : 5
Enter Patient 1 Name : P1
Enter Patient 2 Name : P2
Enter Patient 3 Name : P3
Enter Patient 4 Name : P4
Enter Patient 5 Name : P5
Enter the number of health parameters : 4
Enter Parameter 1 Name : Heart Rate
Enter Parameter 2 Name : Temperature
Enter Parameter 3 Name : SpO2
Enter Parameter 4 Name : Systolic BP
Enter data for  P1
Enter Heart Rate : 75
Enter Temperature : 37
Enter SpO2 : 98
Enter Systolic BP : 120
Enter data for  P2
Enter Heart Rate : 110
Enter Temperature : 39
Enter SpO2 : 92
Enter Systolic BP : 150
Enter data for  P3
Enter Heart Rate : 85
Enter Temperature : 36
Enter SpO2 : 97
Enter Systolic BP : 125
Enter data for  P4
Enter Heart Rate : 120
Enter Temperature : 40
Enter SpO2 : 89
Enter Systolic BP : 160
Enter data for  P5
Enter Heart Rate : 70
Enter Temperature : 37
Enter SpO2 : 99
Enter Systolic BP : 115
health data of the third patient
[ 85  36  97 125]
heart rate of all patients
[ 75 110  85 120  70]
SpO2 values of all patients
[98 92 97 89 99]
patients having heart rate is greater than 100.
[110 120]
patients whose oxygen level is below 95
[98 97 99]
patients whose heart rate is greater than 100 and oxygen level is below 95
(array([0, 1, 2, 3, 4]),)
[[ 75  37  98 120]
 [110  39  92 150]
 [ 85  36  97 125]
 [120  40  89 160]
 [ 70  37  99 115]]
average heart rate
92.0
maximum body temperature
40
classify oxygen levels
['Normal' 'Warning' 'Normal' 'Critical' 'Normal']

"""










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
