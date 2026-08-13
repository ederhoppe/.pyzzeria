"""12. Escribe un programa que te haga preguntas para ordenar una pizza y 
al final se muestre el resumen del pedido"""

print('Bienvenido a la .pyzzeria')
cliente = input('¿A nombre de quien quedaria la orden? ')
orden = input('¿Puedo tomar su orden? ').lower()

if orden == 'si' or orden == 'yes' or orden == 'simon' or orden == 'simonky':
    tamaño = input('¿De que tamaño seria la .pyzza?\n ')
    ingredientes = input('¿De que seria tu .pyzza?\n ')
    bebida = input('¿Incluyes una bebida en tu orden?\n ')
    print(f'Resumen de la orden')
    print(f'Hola {cliente} tu .pyzza seria {ingredientes} en presentacion {tamaño} y tu orden {bebida} incluye bebida')

else:
    print(f'Vuelva pronto {cliente}')
    
    


