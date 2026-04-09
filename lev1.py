# level 1

print("Hello, Hacker!")

name = input("Enter your name: ")
print(f"Welcome,{name}!")

text_num = "1337"
result = int(text_num) + 10
print(result)

num1 = float(input("First number: "))
num2 = float(input("Secound number: "))
print(f"Sum: {num1 + num2}")
print(f"Diff: {num1 - num2}")
print(f"Product: {num1 * num2}")
print(f"Quotient: {num1 / num2}")

text = "rekcah_repus"
reversed_text = text[::-1]
print(reversed_text)

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")
    
is_hacker = True
print(is_hacker)

binary_str = "100101"
decimal_num = int(binary_str,2)
print(decimal_num)

text = "H4ck3r"
result = ""
for i in range(len(text)):
    if i % 2 == 0:
        result += text[i].upper()
    else:
        result += text[i].lower()
print(result)

password = "P@ssw0rd"
vowels = "aeiouAEIOU"
for char in vowels:
    password = password.replace(char,"*")
    print(password)