datos = (("Juan", 18, 4.5), ("Ana", 20, 4.8), ("Pedro", 19, 3.9), ("Laura", 21, 4.2))

def calcular_estadisticas(tuplas):
    if not tuplas:
        raise ValueError('no se permiten tupla vacia')
    mayor = tuplas[0][2]
    menor = mayor
    suma = mayor
    iterador = iter(tuplas)
    next(iterador)
    for tupla in iterador:
        nota = tupla[2]
        if nota > mayor:
            mayor = nota#falta robuzted
        elif nota < menor:
            menor = nota
        suma += nota
    return (mayor, menor, suma / len(tuplas))

def buscar_por_nombre(estudiante, tuplas):
    for tupla in tuplas:
        if estudiante == tupla[0]:
            return f'el estudiante {estudiante} si esta en la tupla'
    return f'el estudiante {estudiante} no esta en la tupla'
   
def conteo_de_apariciones(nota, tuplas):
    contador = 0
    for tupla in tuplas:
        if nota == tupla[2]:
            contador += 1
    return f'sus estudiantes que tienen la nota {nota} son: {contador}'

while True:
    print('1 calcular estadisticas\n2 buscar por nombre\n3 contar cuantos estudiantes tienen la nota elegida en la tupla\n4 salir')
    opcion = input('ingrese su opcion:').strip()
    if opcion == '4':
        break
    elif opcion == '1':
        try:
            resultado = calcular_estadisticas(datos)
            print(f'su mayor es {resultado[0]} su menor es {resultado[1]} su promedio es {resultado[2]}')
        except ValueError as error:
            print(error)
    elif opcion == '2':
        estudiante = input('ingrese el estudiante:').strip()
        print(buscar_por_nombre(estudiante, datos))
    elif opcion == '3':
        try:
             nota = float(input('ingrese su nota:'))
        except ValueError:
            print('solo se permiten numeros')
            continue
        print(conteo_de_apariciones(nota, datos))
    else:
        print('solo elija las opciones disponibles')