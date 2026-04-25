"""num1 = int(input("ingresa el primer numero: "))
num2 = int(input("ingresa el segundo numero: "))

suma = num1 + num2  
resta = num1 - num2
multiplicacion = num1 * num2

print("calculadora chiquita")
print("menu de opciones")
print("1. suma")
print("2. resta")
print("3. multiplicacion")
print("4. division")
print("5. division entera")
print("6. modulo")
calc = input("elige una opcion: ")

match calc:
    case "1": 
        print("la suma es:", suma)
    case "2":
        print("la resta es:", resta)
    case "3":
        print("la multiplicacion es:", multiplicacion)
    case "4":
        if num2 == 0:
            print("no se puede dividir entre cero")
        else:
            print("la division es:", num1 / num2)
    case "5":
        if num2 == 0:
            print("no se puede dividir entre cero")
        else:
            print("la division entera es:", num1 // num2)
    case "6":
        if num2 == 0:
            print("no se puede dividir entre cero")
        else:
            print(f"el modulo es (resto de la division entre {num1} y {num2}):", num1 % num2)
    case _:
        print("opcion no valida")"""

print("tablas de multiplicar")

num = int(input("ingresa el numero del que quieres la tabla de multiplicar: "))
for i in range(1,11):
    print(f"{num} x {i} = {num*i}")
    
        