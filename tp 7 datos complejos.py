#EJERCICIO 1
#precios_frutas = {"Banana" : 1200, "Ananá" : 2500, "Melón" : 3000, "Uva" : 1450}

#precios_frutas["Naranja"] = 1200
#precios_frutas ["Manzana"] = 1500
#precios_frutas ["Pera"] = 2300

#print(precios_frutas)


#EJERCICIO 2
#precios_frutas = {
#    'Banana': 1200,
#    'Ananá': 2500,
#    'Melón': 3000,
#    'Uva': 1450,
#    'Naranja': 1200,
#    'Manzana': 1500,
#    'Pera': 2300
#}

#precios_frutas['Banana'] = 1330
#precios_frutas['Manzana'] = 1700
#precios_frutas['Melón'] = 2800

#print(precios_frutas)


#EJERCICIO 3
#precios_frutas = {
#    'Banana': 1330,
#    'Ananá': 2500,
#    'Melón': 2800,
#    'Uva': 1450,
#    'Naranja': 1200,
#    'Manzana': 1700,
#    'Pera': 2300
#}

#lista_frutas = list(precios_frutas.keys())

#print(lista_frutas)


#EJERCICIO 4
#agenda = {}

#for i in range(5):
#    print(f"Contacto {i + 1}:")
#    nombre = input("Ingresá el nombre del contacto: ")
#    numero = input("Ingresá el número de teléfono: ")
#    agenda[nombre] = numero  

#consulta = input("Ingresá el nombre que querés buscar: ")

#if consulta in agenda:
#    print("El número de", consulta, "es:", agenda[consulta])
#else:
#    print("Ese contacto no está en la agenda.")


#EJERCICIO 5
#frase = input("Ingresá una frase: ")

#palabras = frase.split()

#palabras_unicas = set(palabras)

#conteo = {}
#for palabra in palabras:
#    if palabra in conteo:
#        conteo[palabra] += 1
#   else:
#        conteo[palabra] = 1

#print("Palabras únicas:", palabras_unicas)
#print("Recuento de palabras:", conteo)


#EJERCICIO 6
#alumnos = {}

#for i in range(3):
#    nombre = input(f"Ingresá el nombre del alumno {i+1}: ")
#    print(f"Ingresá las 3 notas de {nombre}:")
    
#    nota1 = float(input("Nota 1: "))
#    nota2 = float(input("Nota 2: "))
#    nota3 = float(input("Nota 3: "))
    
#    alumnos[nombre] = (nota1, nota2, nota3)

#print("\nPromedios de los alumnos:")
#for nombre, notas in alumnos.items():
#    promedio = sum(notas) / len(notas)
#    print(f"{nombre}: {promedio}")


#EJERCICIO 7 
#parcial1 = {101, 102, 103, 104, 105}
#parcial2 = {104, 105, 106, 107}

#ambos = parcial1 & parcial2  # intersección

#solo_uno = parcial1 ^ parcial2  # diferencia

#al_menos_uno = parcial1 | parcial2  # unión

#print("Aprobaron ambos parciales:", ambos)
#print("Aprobaron solo uno de los dos:", solo_uno)
#print("Aprobaron al menos uno:", al_menos_uno)


#EJERCICIO 8 
#stock_productos = {}

#print("Gestión de stock de productos")

#producto = input("Ingresá el nombre del producto: ")

#if producto in stock_productos:
#    print(f"El stock actual de '{producto}' es: {stock_productos[producto]} unidades.")
    
#    agregar = input("¿Querés agregar unidades? (si/no): ").lower()
#    if agregar == "si":
#        unidades = int(input("¿Cuántas unidades querés agregar?: "))
#        stock_productos[producto] += unidades
#        print(f"Nuevo stock de '{producto}': {stock_productos[producto]} unidades.")
#    else:
#        print("No se modificó el stock.")
#else:
#    print(f"El producto '{producto}' no existe en el stock.")
    
#    nuevo = input("¿Querés agregarlo al stock? (si/no): ").lower()
#    if nuevo == "si":
#        unidades = int(input("¿Cuántas unidades tiene?: "))
#        stock_productos[producto] = unidades
#        print(f"Producto '{producto}' agregado con {unidades} unidades.")
#    else:
#        print("No se agregó el producto.")


#EJERCICIO 9
#agenda = {
#    ("lunes", "10:00"): "Reunión de equipo",
#    ("martes", "15:00"): "Clase de inglés",
#    ("martes", "18:00"): "Llevar perra a la veterinaria",
#    ("miércoles", "09:00"): "Consulta médica"
#}

#print("Agenda actual:")
#for clave, evento in agenda.items():
#    dia, hora = clave
#    print(f"{dia} a las {hora}: {evento}")

#dia_consulta = input("\nIngresá el día que querés consultar: ").lower()
#hora_consulta = input("Ingresá la hora (formato HH:MM): ")

#clave_consulta = (dia_consulta, hora_consulta)

#if clave_consulta in agenda:
#    print(f"Actividad para {dia_consulta} a las {hora_consulta}: {agenda[clave_consulta]}")
#else:
#    print("No hay ninguna actividad programada en ese día y hora.")


#EJERCICIO 10
#paises = {
#    "Argentina": "Buenos Aires",
#    "Chile": "Santiago",
#    "Uruguay": "Montevideo",
#    "Paraguay": "Asunción"
#}

#capitales = {}
#for pais, capital in paises.items():
#    capitales[capital] = pais

#print("Diccionario invertido (capital → país):")
#print(capitales)