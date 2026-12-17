#iba a comitear algo de analisis de datos con postgresql pero todavia esstoy muy newbie así que
#hago este simple ejercicio de excepciones para cumplir por hoy

def dividir(a, b):
    try:
        print(a/b)
    except ZeroDivisionError:
        print('la cagaste')

dividir(8, 3)