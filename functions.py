# to greet 
def greet(name, ending = "thank you"):
    print("hello Good Morning!" + name)
    print(ending)

greet("Ram", "Bye")    
greet("Abhay")

#greatest of three 
def greatest(a,b,c):
    if(a > b and a > c):
        return a 
    elif(b > a and b > c ):
        return b 
    elif(c > a and c >b):
        return c  
a = 10
b = 29 
c = 6
print(greatest(a,b,c))

# sum of two numbers
def sum(a,b):
    return a + b
print(sum(2,4))

#  square  number
def square(x):
    return x * x
print(square(8))

# check if odd or even 
def check_odd_even(x):
    if(x % 2 == 0):
        print("even")
    else :
        print("odd")
check_odd_even(8)   

# create a id 
def creatId(num):
    return "23#" + str(num)

print(creatId(5))

# making dictinary using functions
def make_customer(name, email, comapany, age):
    customer = dict(
        name = name,
       email = email,
       comapany = comapany,
       age = age
       
    )
    return customer
print(make_customer("vidu","vidu@gmail.com","xvg",66))


# 
    




    
