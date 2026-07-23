#This program takes inputs to display name, age and height
name = input("type your name ")
age = input("type your age ")
height = input("type your height ")
#This part of the program will add 5 years to the current input age
five_year = int(age) + 5 
print("Hi my name is " + name + " I am age " + age + " and my heigt is " + height)
print("In five years I will be " , five_year)

#This section calculates the area of a rectangle
print()
print("This next section will displays using python to calculate area")
width = 5.5
height = 2
area = (width * height)
print("The area of a rectangle with a width of 5.5 and height of 2 is" , area)