from datetime import datetime
from entidades.cantidad_articulos import Cantidad_articulos

class Venta:
    
    def __init__(self, cliente: str, fecha: datetime, articulos: list[Cantidad_articulos], total: float):
        self.cliente = cliente
        self.fecha = fecha
        self.articulos = articulos
        self.total = total
        
    def calcularTotal(self) -> float:
        total = 0
        for i in self.articulos:
            total += i.precio
        return total