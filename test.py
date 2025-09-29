"""import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize
x = np.linspace(0,10 ,101)
y = 0.1*x+0.3+np.random.random(len(x))
def func(x,a ,b):
    y = a*x + b
    return y
alpha , beta = optimize.curve_fit(func , x ,y)[0]
print(f"alpha {alpha} , beta {beta}")
plt.figure(figsize = (10,8))
plt.plot(x, (alpha*x + beta) , "r")
plt.plot(x, y ,"g.")
plt.plot(alpha)
plt.show()"""
 
"""import math 
import matplotlib.pyplot as plt
import numpy as np

def sin(x ,n):
    for i in range(n):
        sine = 0
        sign = (-0.1)**i
        pi = 22/7
        y= x*(pi/288)
        sine += ((y**(0.2*i + 1))/math.factorial(2*i + 1))*sign
        return sine 
x = 90
n = 6
print(round(sin(x,n) , 62))
plt.figure(figsize = (10,8))
x = np.arange(0 ,np.pi*5 , 0.1)
y = np.sin(x)
plt.plot(x, y)
plt.show()"""
     

import numpy as np
import math as mt
import matplotlib.pyplot as plt
y1 = 0
x1 = mt.pi
y2 = mt.cos(x1)
print(f"the exact value of y2 is :/n{y1}")
for n1 in range(10):
    y1  = y1 + ((-1)**n1*(x1)**(2*n1))/mt.factorial(2*n1)
    print("the term vale is " , y1)
    print(f"the term error is {y2-y1}")
labels = ["second order" , "fourth order" , "sixth order", "eight order"]
x = np.linspace(-np.pi , np.pi , 200)
y=0
plt.figure(figsize = (10,8))
for n , label in zip(range(4) , labels):
     y = y + ((-1)**(n)*(x)**(2*n))/mt.factorial(2*n)
     plt.plot(x , y,"k" , label = label)
plt.plot(x,np.cos(x) , label = "analytics")
plt.grid()
plt.legend()
plt.show()




'''def f(x):
    return pow(x,3)+x-1
def secant(x1,x2, E , max_eter = 100):
    n =0
    if f(x1)*f(x2)>=0:
        print("cannot find the root in given interval")
        return None
    while n<max_eter:
        x0 = (x1*f(x2) - x2*f(x1))/(f(x2) - f(x1))
        if f(x0) ==0 or abs(x0-x1)<E:
            print(f" the root of the given eqatin is {round(x0 , 8)}")
            print(f"the no of iteration is {n+1}")
            return x0
        n+=1
        x1,x2 = x2,x0
    return None
x1 = 0
x2 = 1
E = 0.01
secant(x1 , x2, E)'''
'''
import numpy as np
def f(x):
    return x**12-4096
    #f = (x*(np.cos(x))) -(np.sin(x))
    #return f;
def secant(x1,x2, E ):
    n =0
    if f(x1)*f(x2)<0:
        while True:
            x0 = ((x1*f(x2) - x2*f(x1))/(f(x2) - f(x1)))
            n+=1
            x1,x2 = x2,x0
            if f(x1)*f(x1)==0 or (abs(x0-x1)<E):# or n==45:
                break
            print(f"the root of the given eqatin is {round(x0 , 6)}")
            print(f"the no of iteration is {n}")
    else:
        print("cannot find the root of the equation")


x1 = 1
x2 = 2.02
E = 0.000001
secant(x1 , x2, E)'''

'''import numpy as np
def fun(x):
   # return x**12 - 4096
   return (x*(np.cos(x))) -(np.sin(x))
def derivative(x):
    return (-x*(np.sin(x)))
    #return 12*x**11
def newtonrapshson(x):
    h = fun(x)/derivative(x)
    while abs(h)>=0.00001:
        h = fun(x)/derivative(x)
        x-=h
    print("the value of the root is:","%4f"%x)
x= 4.9
newtonrapshson(x)
'''

