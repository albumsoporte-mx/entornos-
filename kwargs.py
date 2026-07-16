
"""
ARGS and KWARGS
Args: argumentos posicionales es una tupla de valores que se pasan a una función
Kwargs: argumentos con nombre es un diccionario de valores que se pasan a una función
"""


def this_is_a_param(*args):
    print(args)
    
    

class NewsSystemError(Exception):
    """
        Error  generan en la aplicacion de noticias
    """
    pass

class APIKeyError(NewsSystemError):
    """
        Error generado cuando la API KEY no es valida
    """
    pass


def this_is_a_kwargs(**kwargs):
    print(kwargs)

print(this_is_a_kwargs(name="Alice", age=30))   


def newsapi_client(api_key,query,timeout=30 ,retries = 3):
    """
        Consulta la News API y devuelve los resultados en formato JSON.

        DESCRIPCIÓN:
        Construye una URL de consulta codificando los parámetros de búsqueda 
        y la clave de autenticación. Realiza una petición HTTP utilizando `urllib`
        y decodifica la respuesta en un diccionario de Python. Si la petición 
        falla por problemas de credenciales o errores del servidor, el error 
        es interceptado y transformado.

        ARGS:
            api_key (str): Clave de acceso provista por News API para autenticar la petición.
            query (str): Término o frase de búsqueda para filtrar las noticias.
            timeout (int, opcional): Tiempo límite en segundos para esperar la respuesta 
                del servidor. Por defecto es 30.
            retries (int, opcional): Número de reintentos en caso de fallo de red. 
                Por defecto es 3. *(Nota: Falta implementar la lógica en el cuerpo).*

        RETURNS:
            dict: Un diccionario con la estructura de datos JSON devuelta por la API.
            None: Si ocurre una excepción genérica inesperada.

        EXCEPTIONS:
            APIKeyError: Se genera cuando el servidor responde con un error HTTP 
                (por ejemplo, errores 401 de no autorizado o 403 de prohibido).

        EXAMPLE:
            >>> mi_key = "a1b2c3d4e5f6g7h8i9j0"
            >>> datos = newsapi_client(api_key=mi_key, query="Python", timeout=15)
            >>> print(datos['status'])
            'ok'
    """

    try:
        url_string = urllib.parse.urlencode({
            "apiKey": api_key,
            "q": query,
        })
        url = f"{BASE_URL}?{url_string}"
        
        with urllib.request.urlopen(url, timeout=timeout) as response:
            data = response.read().decode("utf-8")
            json_data = json.loads(data)
            return json_data
        
        return f"News API Client: api_key={api_key}, query={query}, timeout={timeout}, "
    except urllib.error.HTTPError as e:
        raise APIKeyError("Ocurrio un error con la API KEY") 
    except Exception as e:
        print(type(e))
        
        
def guardian_client(api_key,section,from_date,timeout=30 ,retries = 3):
    return f"Guardian Client: api_key={api_key}, section={section}, from_date={from_date}, timeout={timeout},  "   



API_KEY = "c566d0c98c1b4a69af2ca280d8cac307"
BASE_URL = "https://newsapi.org/v2/everythingghvsdkfhgv<fhv"


import urllib.parse
import urllib.request


def feat_news(api_name,*args, **kwargs):
   """
        Orquesta la conexión flexible hacia diferentes APIs de noticias.

        DESCRIPCIÓN:
        Actúa como una función de fábrica (Wrapper/Factory) que centraliza la 
        configuración base de conexión (tiempo de espera y reintentos) y despacha 
        la ejecución hacia el cliente de la API correspondiente. Permite extender 
        fácilmente el soporte a nuevos proveedores mapeándolos en el diccionario interno.

        ARGS:
            api_name (str): Nombre identificador del proveedor de noticias. 
                Valores soportados: 'newsapi', 'guardian'.
            *args: Argumentos posicionales variables que se retransmitirán de forma 
                directa al cliente seleccionado (típicamente 'api_key' y 'query').
            **kwargs: Argumentos de palabra clave arbitrarios. Se utilizan para 
                sobrescribir los valores por defecto de 'timeout' y 'retries', o para
                pasar configuraciones adicionales al cliente final.

        RETURNS:
            dict: Los datos estructurados de las noticias devueltos por el cliente 
                específico de la API.
            mixed: El tipo de dato resultante según lo que retorne la función ejecutada.

        EXCEPTIONS:
            ValueError: Si el 'api_name' provisto no se encuentra registrado en el 
                diccionario de clientes soportados.
            TypeError: Si el cliente seleccionado no es invocable (falla antes de la 
                modificación preventiva).

        EXAMPLE:
            >>> # Uso básico sobrescribiendo el timeout por defecto
            >>> noticias = feat_news('newsapi', 'mi_api_key', 'tecnologia', timeout=10)
            
            >>> # Uso alternativo apuntando a otro proveedor
            >>> noticias_guardian = feat_news('guardian', 'key_guardian', 'economía')
    """
    
    base_config = {
        'timeout': 30,
        'retries': 3,
    }
    
    config = {**base_config, **kwargs}
    
    api_client = {
        'newsapi': newsapi_client,
        'guardian': guardian_client,
    }
    
    client = api_client.get(api_name)
    
    return client(*args, **config)

response_data = None
try:
    response_data = feat_news('newsapi', api_key = API_KEY, query="Apple")
except APIKeyError as e:
    print(f"API Key Error: {e}")

if response_data:
    for article in response_data['articles']:
        print(article['title'])
