# calculadora.py
# Materia: Informática
# Programa de retos: Calculadora
# Autor: Carlos Daniel Morales Aguilar
# Grupo: 6010

# Solicitar valores
valor1 = float(input("Ingresa un valor"))          
valor2 = float(input("Ingresa un segundo valor"))  

# Mostrar menú de operaciones
print("\nElige la operación que deseas realizar")
print("1. Suma")
print("2. Resta")
print("3. multiplicación")
print("4. división")

opción = input("Ingresa el número de la opción")

# Evaluar la opción seleccionada
if opción == "1":
    resultado = valor1 + valor2
    print("El resultado de la suma es:", resultado)
elif opción == "2":
    resultado = valor1 - valor2
    print("El resultado de la resta es:", resultado)
elif opción == "3":
    resultado = valor1 * valor2
    print("El resultado de la multiplicación es:", resultado)
elif opción == "4":
    if valor2 != 0: # Evitar división entre cero
        resultado = valor1 / valor2
        print("El resultado de la división es:", resultado)
    else:
        print("Error: No se puede dividir entre cero")
else:
    print("Opción no válida")