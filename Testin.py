while True:
    try:
        numero = int(input('Dame un número: '))
        resultado = 10 / numero
        print(f'10 / {numero} = {resultado}')
        break
    except ValueError:
        print('Eso no es un número')
    except ZeroDivisionError:
        print('No se puede dividir entre cero')
