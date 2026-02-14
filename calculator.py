import math
while True:
 calculator = input("what operator (+,-,*,/,mocnina,odmocnina,pythagor (konec)): ")
 
 if calculator == "konec":
  break
 
 elif calculator == "+":
  first_num = float(input("first number:  "))
  second_num = float(input("+ second numbe:  "))
  result = first_num + second_num
  print(round(result,4))
 
 elif calculator == "-":
  first_num = float(input("first number:  "))
  second_num = float(input("- second numbe:  "))
  result = first_num - second_num
  print(round(result,4))

 elif calculator == "*":
  first_num = float(input("first number:  "))
  second_num = float(input("* second numbe:  "))
  result = first_num * second_num
  print(round(result,4))

 elif calculator == "/":
  first_num = float(input("first number:  "))
  second_num = float(input("/ second numbe:  "))
  result = first_num / second_num
  print(round(result,4))
 
 elif calculator == "mocnina":
  first_num = float(input("first number:  "))
  second_num = float(input(" power to:  "))
  result = pow(first_num,second_num)
  print(round(result,4))
 
 elif calculator == "odmocnina":
  first_num = float(input("root of:  "))
  result = math.sqrt(first_num)
  print(round(result,4))
 
 elif calculator == "pythagor":
  a = int(input("napiš mi odvěsnu a\n"))
  b = int(input("napiš mi odvěsnu b\n"))
  c = math.sqrt(pow(a, 2) + pow(b, 2))
  print(c)
 
 
 
 
 

