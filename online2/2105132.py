import numpy as np
import matplotlib.pyplot as plt
import discrete_signal as ds
import LTI_Discrete as lti


# Input for first polynomial
d1 = int(input("Degree of the first polynomial: "))
poly1 = list(map(int, input("Coefficients: ").split()))
poly1.reverse()


# Input for second polynomial
d2 = int(input("Degree of the second polynomial: "))
poly2 = list(map(int, input("Coefficients: ").split()))
poly2.reverse()


# Multiply the polynomials using Discrete-Time Convolution
polynomial = ds.discrete_signal(d1)
polynomial2 = ds.discrete_signal(d2+d1)
for i in range(d1+1):
    polynomial.set_value_at_time(i, poly1[i])

for i in range(d2+1):
    polynomial2.set_value_at_time(i, poly2[i])

result=[]
output=ds.discrete_signal(d1+d2)
for i in range(0,d1+1):
    t=polynomial2.multiply_const_factor(poly1[i])
    t.shift_signal(i)
    output.add(t)



# Print the result
output.plot()