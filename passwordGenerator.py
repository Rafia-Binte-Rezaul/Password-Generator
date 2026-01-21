import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
len_input = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))


atr = ''

for variable in range(0, len_input):
    myvalue = random.choice(letters)
    atr += myvalue



btr = ''

for variable in range(0, nr_numbers):
    myvalue = random.choice(numbers)
    btr += myvalue



ctr = ''

for variable in range(0, nr_symbols):
    myvalue = random.choice(symbols)
    ctr += myvalue


the_pass = atr + btr + ctr


listing = []    

listing += the_pass

random.shuffle(listing)

result = ""
for myresult in listing:
    result += myresult
print(f"Your password is: {result}")



