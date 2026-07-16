# PEP 257

def hola():
    """
    DESCRIPCIÓN:
    Esta función imprime un saludo en español.
    ARGS:
    RETURNS:
    None
    EXCEPTIONS:
    None
    EXAMPLE:
    >>> hola()
    """
    print("Hola, ¿cómo estás?")
    
    

print(hola.__doc__)  # This will print the docstring of the function
    
help(hola)