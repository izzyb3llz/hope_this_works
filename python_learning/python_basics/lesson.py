#this is a comment
#they are notes for you as a programmer
#comments are ignored by python
print("Hello, World!") #this line prints a message to the screen
#variables sotre information for later use
name = "Isabella" # storing a string in a variable
#string variables are normally enclosed in quotes
age = 16 # storing am interger in variables
#intergers are whole numbers without decimal points
height = 5.2 # sotring a float in a variable
#floats are numbers without decimal points 
is_student= True # storing boolean in a variable
#boolean represents True or False values
#printing the variables
print("Name",name)
print("Age",age)
print("Height",height)
print("Is Student", is_student)
#concatenting strings is what we do to join
#variables together for display
#its representated by the + symbol
print("Hello, my name is " + name + ", I am " + str(age) + " years old, my height is " + str(height) + " feet, and it is " + str(is_student))
#f-strings are another way to format strings
print(f"Hello, my name is {name}, i am {age} years old, my haight is {height}, and it is {is_student}")
#create five more variables of dofferent types
city = "Chicago"
temperature = 72.5 
is_raining = False
num_friends = 5
favorite_food = "Pizza"
print(f"Hello,I live in {city}, it is {temperature} degrees, it is raining {is_raining}.")
print(f"I have {num_friends} friends, and my favorite food is {favorite_food}")
