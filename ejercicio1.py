cantidadValida = False
cantidadCotizaciones = 0

while not cantidadValida:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
        if cantidadCotizaciones > 0:
            cantidadValida = True
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

sociosVip = 0
sociosRegulares = 0
montoTotal = 0

for numeroCotizacion in range(1, cantidadCotizaciones + 1):
    print(f"--- Cotización {numeroCotizacion} ---")

    codigoValido = False
    codigoSocio = ""

    while not codigoValido:
        codigoSocio = input("Ingrese código del socio: ")
        tieneEspacio = False
        tieneNumero = False

        for caracter in codigoSocio:
            if caracter == " ":
                tieneEspacio = True
            if caracter.isdigit():
                tieneNumero = True

        if len(codigoSocio) >= 6 and not tieneEspacio and tieneNumero:
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    planValido = False
    plan = ""

    while not planValido:
        plan = input("Ingrese plan (A, B o C): ").upper()
        if plan == "A" or plan == "B" or plan == "C":
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    mesesValidos = False
    meses = 0

    while not mesesValidos:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if 1 <= meses <= 12:
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    valorMensual = 0
    matricula = 0
    porcentajeDescuento = 0

    match plan:
        case "A":
            valorMensual = 40000
            matricula = 0
            if meses >= 6:
                porcentajeDescuento = 20
            elif meses >= 3:
                porcentajeDescuento = 10
            else:
                porcentajeDescuento = 0
        case "B":
            valorMensual = 32000
            matricula = 10000
            if meses >= 6:
                porcentajeDescuento = 20
            elif meses >= 3:
                porcentajeDescuento = 10
            else:
                porcentajeDescuento = 0
        case "C":
            valorMensual = 25000
            matricula = 10000
            if meses >= 6:
                porcentajeDescuento = 12
            elif meses >= 3:
                porcentajeDescuento = 5
            else:
                porcentajeDescuento = 0

    subtotal = valorMensual * meses
    descuento = subtotal * porcentajeDescuento // 100
    totalPagar = subtotal - descuento + matricula

    if totalPagar >= 150000:
        clasificacion = "Socio VIP"
        sociosVip += 1
    else:
        clasificacion = "Socio Regular"
        sociosRegulares += 1

    montoTotal += totalPagar
    print(f"Total a pagar: ${totalPagar} - {clasificacion}")

print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {sociosVip}")
print(f"Socios regulares: {sociosRegulares}")
print(f"Monto total cotizado: ${montoTotal}")