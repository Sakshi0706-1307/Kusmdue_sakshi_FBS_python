###percentage marks(1)
m1 = int(input("Enter maarks of subject 1:"))
m2 = int(input("Enter maarks of subject 2:"))
m3 = int(input("Enter maarks of subject 3:"))
m4 = int(input("Enter maarks of subject 4:"))
m5 = int(input("Enter maarks of subject 5:"))

gain_marks = m1+m2+m3+m4+m5
percentage = (gain_marks/500)*100
print(f'percentage is{percentage}%.')

###area of rectangle(2)
num1 = int(input("enter length :"))
num2 = int(input("enter bridth : "))
area = num1*num2
print(f'area of rectangle of {num1} and {num2} is {area}.')

######3rd angle of triangle(3)
angle1 = int(input("enter the value of A :"))
angle2 = int(input("enter the value of B :"))

angle3 = 180-(angle1+angle2)
print(f'3rd angle of triangle:{angle3}.')

####quadratric equation(find the root of quadratic equation)(4)
a = int(input("enter the value of a:" ))
b = int (input("enter the value of b:"))
c = int(input("enter the value of c:"))


squareoot = ((b**2)-(4*a*c))**0.5


result1 = (-b+squareoot)/2*a
result2 = (-b-squareoot)/2*a

print(result1)
print(result2)

#quotient and remainder(6)
dividend = int(input("Enter first number:"))
divisor = int(input("enter the second number:"))
quotient = dividend//divisor
remainder = dividend%divisor
print(f"quotient:{quotient},remainder{remainder}")

###simpleintrest(7)
P =int(input("enter the pricipal:"))
R =int(input("enter Rate:"))
T = int(input("enter time:"))
SI = (P*R*T)/100
print(f"simple interest:{SI}")

###compound intrest(8)
P =int(input("enter the pricipal:"))
R =int(input("enter Rate:"))
T = int(input("enter time:"))
CI = P*((1+R/100)**T)-P
print(f"compound interest:{CI}")

#####calculate days weeks years(9)
days = int(input("Enter days:"))
years = days//365

days = days%365

weeks = days//7

days = days% 7

print(f'{years}years {weeks}weeks {days}days')


##find the volume of sphere(10)
r = int(input("enter the radius of sphere:"))
volume = (4/3)*3.14*r*r*r 
print(f'volume of sphere:{volume}')


###area of circumference circle(11)
r = int(input("enter radius of the circle:"))
area = 3.14*r*r 
circumference = 2*3.14*r 
print("area of circle = ",area)
print("circumference of circle =",circumference)
