#Calculations Homework
import math

a = 1
b = 2
c = -5

delta = b**2 - 4*a*c
x1 = (-b+math.sqrt(delta))/(2*a)
x2 = (-b-math.sqrt(delta))/(2*a)
# OR
x1 = (-b+delta**0.5)/(2*a)
x2 = (-b-delta**0.5)/(2*a)
print("x1 = ",x1)
print("x2 = ",x2)