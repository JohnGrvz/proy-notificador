from typing import Protocol
from rich.console import Console

console = Console()

# ---------- Interfaz ---------
class Notificador():
    """
    Define el contrato que cualquier notificador debe seguir
    """

    def enviar(self,mensaje:str) ->bool: ...


class NotificadorEmail:
    def __init__(self,email:str) ->None:
        self.email=email

    def enviar(self,mensaje:str) ->bool:
        if '@' not in self.email:
            return False
        console.print (f"[blue]Enviando email a {self.email}:[/blue] {mensaje}")
        return True

class NotificadorSMS:
    def __init__(self,numero:str):
        self.numero = numero
        
    def enviar(self,mensaje:str) ->bool:
        if not self.numero.isdigit():
            return False
        console.print(f"[green]Enviando SMS al {self.numero}: [/green] {mensaje}")
        return True
    

def difundir_alerta(mensaje:str,servicios:list[Notificador]) ->int:
    """
    Envia un mensaje a multiples servicios y retorna cuantos fueron exitosos
    """
    exitos:int = 0
    for servicio in servicios:
        if servicio.enviar(mensaje):
            exitos += 1
    return exitos