# This is a sample Python script.

# Press Mayús+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

#Ejercicio1 Presupuesto de una impresión 3D

PRECIO_BOBINA = 24
GRAMOS_BOBINA = 1000
PRECIO_KW = 0.15
POTENCIA_KWH = 0.12
IVA = 21
LIMITE_MINUTOS_LARGA = 240
MINUTOS_POR_HORA = 60

#DATOS 2
gramos = int(input("Gramos de filamento: "))
minutos_totales = int(input("Minutos de impresion: "))

#DATOS 3
horas = minutos_totales // MINUTOS_POR_HORA
minutos = minutos_totales % MINUTOS_POR_HORA

coste_material = (gramos / GRAMOS_BOBINA) * PRECIO_BOBINA
horas_decimales = minutos_totales / MINUTOS_POR_HORA
coste_electricidad = horas_decimales * POTENCIA_KWH * PRECIO_KW
subtotal = coste_material + coste_electricidad
importe_iva = subtotal * IVA
total = subtotal + importe_iva
impresion_larga = minutos_totales > LIMITE_MINUTOS_LARGA

#RESULTADOS

print("-" * 25)
print(f"Tiempo: {horas} h {minutos} min")
print(f"Material: {coste_material:.2f} €")
print(f"Electricidad: {coste_electricidad:.2f} €")
print(f"IVA (21%): {importe_iva:.2f} €")
print(f"Total: {total:.2f} €")
print(f"¿Impresión larga? {impresion_larga}")
print("-" * 25)

