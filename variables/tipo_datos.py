# Programa: Ficha secreta del superheroe

# Tipos de datos basicos en accion 

#str (Texto)
nombre = "Capitana Marvel"
poder_principal = "Controlar los bugs con la mente"

#int (Numero entero)
edad = 28
misiones_completadas = 150

#float (numero decimal)
nivel_energia = 99.8
# nivel_energia = "nuevo valor" cabe aclarar que python es dinamico, su valor puede cambiar

#bool (booleano)
tiene_capa = True
es_villano = False
#cabe destacar que los booleano se deben poner con la primera letra en mayuscula, True o False

#NoneType (sin valor)
compania_actual = None

#imprimir datos
print("=== Ficha Secreta Del Superheroe ===")
print("nombre:", nombre, "Poder Principal:", poder_principal)
print("Edad:", edad, "Misiones Completadas:", misiones_completadas)
print("Nivel de Energia:", nivel_energia)
print("Tiene Capa?", tiene_capa, "Es villano?", es_villano)
print("Compania Actual:", compania_actual)

print(type(compania_actual))