MAX_RECARGAS = 5
LIMITE_TRAMO_1 = 20
LIMITE_TRAMO_2 = 50
PRECIO_TRAMO_1 = 0.45
PRECIO_TRAMO_2 = 0.40
PRECIO_TRAMO_3 = 0.35
CUOTA_CONEXION = 1.50


recargas_validas = 0
energia_total = 0.0
recaudacion = 0.0
recarga_mas_cara = 0.0

for num_recarga in range(1, MAX_RECARGAS +1):
    entrada = input(f"Recarga {num_recarga}. KWh cargados (o 'fin'): ")

    if entrada.lower() == "fin":
        break

    try:
        Kwh = float(entrada)
        if Kwh <= 0:
            raise ValueError("Los Kwh deben ser un número mayor que 0.")
    except ValueError:
        print("Dato incorrecto: los Kwh deben ser un número mayor que 0.")
    else:
        tiene_app = input("¿Tiene la app municipal? (s/n): ").lower() == "s"

        if Kwh <= LIMITE_TRAMO_1:
            precio_Kwh = PRECIO_TRAMO_1
        elif Kwh <= LIMITE_TRAMO_2:
            precio_Kwh = PRECIO_TRAMO_2
        else:
            precio_Kwh = PRECIO_TRAMO_3

        conexion = 0.0 if tiene_app else CUOTA_CONEXION
        importe = Kwh * precio_Kwh + conexion

        print(f"Importe: {importe:.2f} € ({precio_Kwh:.2f} €/Kwh, conexión {conexion:.2f} €)")

        recargas_validas += 1
        energia_total += Kwh
        recaudacion += importe
        if importe > recarga_mas_cara:
            recarga_mas_cara = importe
    finally:
        print("-"* 35)
else:
    print("se ha alcanzado el máximo de 5 recargas.")

if recargas_validas == 0:
    print("No se ha registrado ninguna recarga.")
else:
    importe_medio = recaudacion / recargas_validas
    print(f"Recargas: {recargas_validas}")
    print(f"Energia total: {energia_total:.1f} KWh")
    print(f"Recaudación: {recaudacion:.2f} €")
    print(f"Importe medio: {importe_medio:.2f} €")
    print(f"Recarga más cara: {recarga_mas_cara:.2f} €")

