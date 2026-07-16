lista:list = [1, 2, 3, 4, 5,6,7,8,9,10]
pairs:list = []

for num in lista:
    if num % 2 == 0:
        pairs.append(num)
        


def is_pair(num:int) -> bool:
    """
    Función que determina si un número es par.

    Args:
        num (int): Número a evaluar.

    Returns:
        bool: True si el número es par, False en caso contrario.
    """
    return num % 2 == 0

pairs_filter = filter(is_pair, lista)      
        
print(f"Los números pares son: {pairs}")