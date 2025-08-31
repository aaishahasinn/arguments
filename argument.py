'''
def total_calc(bill_amount,tip_perc):
    total= bill_amount*(1+0.01*tip_perc)
    total= round(total,2)
    print(f"please pay {total}$")
total_calc(150,20)
'''

'''
def cube(number):
    return number*number*number

def by_three(number):
    if number %3==0:
        return cube(number)
    else:
        return False
print(by_three(9))
print(by_three(4))
'''

'''
def factorial(x):
    #this is a recursive function to find the factorial of an integer
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
    
print(factorial.__doc__)
print("the factorial of 0:",factorial(0))
print("the factorial of 2:",factorial(2))
print("the factorial of 5:",factorial(5))
'''

def employee(name):
    print(name)

def salary(exp):
    if exp>=5:
        return 3000000
    elif exp>=3:
        return 1000000
    else:
        return 500000
employee("ran")
a= salary(15)
print("the salary of employee is ",a)