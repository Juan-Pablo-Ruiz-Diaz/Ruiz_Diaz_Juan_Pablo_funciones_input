import Validate

def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None:
    num =int(input(mensaje))
    intentos = 0
    while Validate.validate_number(num, maximo, minimo) == False:
        print(mensaje_error)
        intentos += 1
        print(f"usted a usado {intentos} de {reintentos}")
        if intentos < reintentos:
            num =int(input(mensaje))
        else:
            return None
    return num
    


def get_int(mensaje: str, mensaje_error: str, minimo: int, maximo: int, reintentos: int) -> int | None:
    num =float(input(mensaje))
    intentos = 0
    while Validate.validate_number(num, maximo, minimo) == False:
        print(mensaje_error)
        intentos += 1
        print(f"usted a usado {intentos} de {reintentos}")
        if intentos < reintentos:
            num =float(input(mensaje))
        else:
            return None
    return num



def get_string(longuitud: int, mensaje: str, mensaje_error: str, reintentos: int) ->str | None:
    print(mensaje)
    palabra =str(input(mensaje))
    intentos = 0
    while Validate.validate_length(palabra, longuitud) == False:
        print(mensaje_error)
        intentos += 1
        print(f"usted a usado {intentos} de {reintentos}")
        if intentos < reintentos:
            palabra =str(input(mensaje))
        else:
            return None
    return palabra



