def escribir_record(modo, marcador, porcentaje, dinero):
    print("\nPulsa 'Enter' si no quiere guardar, o su nombre (menos de 16 carácteres) si quiere guardar")
    nombre = input("Guardar record: ")
    while (len(nombre) > 15):
        nombre = input("Menos de 16 carácteres: ")

    if nombre == "": return
    
    nuevo_record = f"{nombre:<15}    {marcador:>4} {f'{porcentaje}%':>4}  {dinero}€\n"
    records = leer_records(modo)

    for linea in records[1:]:
        linea = linea.strip()
        otros, porcentaje_actual, void, dinero_actual = linea.rsplit(" ", 3)

        porcentaje_actual = float(porcentaje_actual.replace("%", ""))
        dinero_actual = float(dinero_actual.replace("€", ""))

        if (dinero > dinero_actual
          or (dinero == dinero_actual and porcentaje > porcentaje_actual)
          or dinero == dinero_actual):

            records.insert(records.index(linea + "\n"), nuevo_record)

            with open("records-" + str(modo) + ".txt", "w", encoding="utf-8") as archivo:
                archivo.writelines(records)

            return

    records.append(nuevo_record)

    with open("records-" + str(modo) + ".txt", "w", encoding="utf-8") as archivo:
        archivo.writelines(records)

def leer_records(modo):
    try:
        with open("records-" + str(modo) + ".txt", "r", encoding="utf-8") as archivo:
            contenido = archivo.readlines()

        return contenido
    except:
        with open("records-" + str(modo) + ".txt", "w", encoding="utf-8") as archivo:
            archivo.write("======= TABLA DE RECORDS " + str(modo) + " =======\n")

        return ["======= TABLA DE RECORDS " + str(modo) + " =======\n"]

def records(modo):
    records = leer_records(modo)

    print("")
    for linea in records:
        print(linea.strip())

    for i in range(6 - len(records)):
        print("---------------    ---- ----  -----")
