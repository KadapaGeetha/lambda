double = lambda x:x *2
print(double(10))

#find remainder
remainder = lambda a,b:a % b
print(remainder(17,5))

#Check whether a number is divisible by 5
number = lambda a : a % 5 == 0
print(number(4))
print(number(5))

#find the smaller of two 
smaller = lambda a,b: a if a < b else b
print(smaller(4,5))

#Celsius to Fahrenheit
fahrenheit = lambda c: (c * 9/5) + 32
print(fahrenheit(25))

#Using map() + lambda
# Add 5 to every number
numbers = [10, 20, 30, 40, 50]
result = list(map(lambda x: x + 5, numbers))
print(result)

#Convert names to uppercase
names = ["aparna", "ravi", "priya", "kiran"]
result = list(map(lambda name: name.upper(), names))
print(result)

#Using filter() + lambda
#Find ages 18 and above
ages = [12, 18, 25, 15, 30, 10, 22]
result = list(filter(lambda age: age >= 18, ages))
print(result)

#Find names having more than 4 characters
names = ["Ram", "Aparna", "Ravi", "Priyanka", "Sai"]
result = list(filter(lambda name: len(name) > 4, names))
print(result)

#Using sorted() + lambda
#Sort students based on marks — highest to lowest
students = [
    ("Aparna", 85),
    ("Ravi", 72),
    ("Priya", 95),
    ("Kiran", 65)
]
result = sorted(students, key=lambda student: student[1], reverse=True)
print(result)