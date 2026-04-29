# Write your code here :-)
name = ''
while name != 'your name':
    print('Please type your name')
    name = input('>')
print('Thank you!')
'''
As you can see it will keep on telling the user to type
your name continusouly until the phrase 'your name' is
typed
'''

while True:
    print('Please type your name.')
    name = input('>')
    if name == 'your name':
        break
print('Thank you!')

#Using continue in loops

while True:
    print('Who are you?')
    name = input('>')
    if name != 'Joe':
        continue
    print('Hello Joe. What is the password? (It is a fish.)')
    password = input('>')
    if password == 'swordfish':
        break
print('Access granted')

print('Hello')
for i in range(5):
    print('On this iteration, i is set to '+ str(i))
print('Goodbye')

#Using modules
import random
for i in range(5):
    print(random.randint(1, 10))

