new_file = open('New_File.txt', 'x')
new_file.close()

import os
print("Checking if 'my_file.txt' exists or not... ")
if os.path.exists('my_file.txt'):
    os.remove('my_file.txt')
else:
    print("The file does not exist.")

my_file = open('my_file.txt', 'w')
my_file.write("Hello! I am Penguin. My name is Tasta and I am 32 years old.\nLet's have fun!")
my_file.close()

os.remove('Codingal.txt')
os.rmdir('ExampleFolder')