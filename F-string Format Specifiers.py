edad = 16
textif= f"eres {'mayor' if edad >= 18 else 'menor'} de edad"

print(textif)

"""
    - Textos formateados con f-string
"""
balance_banck = 120000000
text = f"El balance de la cuenta es: {balance_banck:,} "
# text = f"El balance de la cuenta es: {balance_banck:,.2f} " 120,000,000,.00
print(text)


stock_price  = 1.405
text = f"El precio de la acción es: {stock_price:.2f} "
print(text)


# Ceros a la izquierda

user_id = 1
text = f"El id del usuario es: {user_id:05d} "
print(text)


# formato a tablas 
# con :> se alinea a la derecha 
# con :< se alinea a la izquierda

products = "Laptop"
price = 1200
text = f"El producto {products:>15} | tiene un precio de {price} "
print(text)

from datetime import datetime

date = datetime(2024, 6, 15, 12, 30)
text = f"La fecha y hora actual es: {date: %A %d de %B del %Y a las %H:%M:%S} "
print(text)


text_center = f"{'Hola Mundo':^30}"
print(text_center)

## porcentajes
precio = 100
porcentaje = 0.25

descuento = 0.25

print(f"{descuento}")      # 0.25
print(f"{descuento:.0%}")  # 25%
print(f"{descuento:.1%}")  # 25.0%
print(f"{descuento:.2%}")  # 25.00%