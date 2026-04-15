# Programa: Registro de exploradir espacial

#Asignar valores a la variable

nombre_explorador = "Alex ubago"
planeta_origen = "Luna vega"
edad_explorador = 28
misiones_completadas = 30
nivel_energia = 90.5

# for = 15 #esto es un error porque no se puede usar una palabra reservada de python como variable
Nivel_Energia = 92.6 #no es una buena practica porque python es sensible a mayusculas y minusculas
NIVEL_ENERGIA = 100.00 # Se concidera una constante
nivel_energía = 80.8 # no se deben de usar caracteres especiales (acentos, ñ)

#Imprimir los valores
print("=== Registro de explorador ===")
print("Nombre del explorador:", nombre_explorador)
print("Planeta de origen:", planeta_origen)
print("Edad del explorador:", edad_explorador)
print("Misiones completadas:", misiones_completadas)
print("Nivel de energia:", nivel_energia)
print("Nivel de energia:", Nivel_Energia)
print("Nivel de energia:", NIVEL_ENERGIA)
print("Nivel de energia:", nivel_energía)