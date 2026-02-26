from entidades.cantidad_articulos import Cantidad_articulos
from entidades.venta import Venta
from datetime import datetime

articulo1 = Cantidad_articulos("lechuga", "1 pieza", 50)
articulo2 = Cantidad_articulos("lata de frijoles", "1 lata", 80)
articulo3 = Cantidad_articulos("tortillas", "1 kilo", 25)

articulos = [articulo1, articulo2, articulo3]

object1 = Venta("angel", datetime.now(), articulos, 0)

precio_total = object1.calcularTotal()

for i in object1.articulos:
    print(i.nombre,
          i.cantidad,
          i.precio)

print(f"El precio total de la venta es de {precio_total}")
print("")
