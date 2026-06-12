eur_mxn = 23.70
usd_mxn = 20.75

tipo_conversion = str.upper(input("Ingrese la moneda de origen para la conversion(EUR/USD): "))


if tipo_conversion.upper() == "EUR":
    monto_convertir = float(input("Ingrese monto a convertir: "))
    result = monto_convertir * eur_mxn
    print("El monto", monto_convertir, "convertido a euro es de: ", result)
elif tipo_conversion.upper() == "USD":
    monto_convertir = float(input("Ingrese monto a convertir: "))
    result = monto_convertir * usd_mxn
    print("El monto", monto_convertir, "convertido a dolar es de: ", result)
else:
    print("La conversion que rquieres no esta disponible de momento")