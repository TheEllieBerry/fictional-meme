# Calling functions
name= input("What's your name? : ")

# Conditionals
if name == 'Ellie':
    print('Hello, ' + (name) + ' Berry')
else:
        print('Hello, ' + (name))

# For loops

# inclusive, exclusive
students = {1:"Ellie", 2:"Val", 3:"Dove", 4:"Kuyono"}
for key, value in students.items():
    print(key, value)

# while loops
KeepAlive = True
count = 0
while KeepAlive:
    inp = input("Quit? (7)")
    if inp == "7": KeepAlive = False
