from decimal import Decimal

from frontend.catalogo import CATALOGO_PRODUCTOS


def obtener_producto_por_id(producto_id):
    # Los ID son enteros. True y False no deben coincidir con 1 y 0.
    if type(producto_id) is not int:
        return None
    return next((p for p in CATALOGO_PRODUCTOS if p["id"] == producto_id), None)


def _producto_y_precio(producto_id):
    producto = obtener_producto_por_id(producto_id)
    if producto is None:
        raise ValueError("El producto no está disponible.")

    # El catálogo ya incluye el descuento en el precio de venta.
    valor = producto.get("precio")
    if type(valor) not in (int, float, Decimal):
        raise ValueError("El precio del producto no es válido.")
    precio = Decimal(str(valor))
    if not precio.is_finite() or precio < 0:
        raise ValueError("El precio del producto no es válido.")
    return producto, precio


def agregar_producto(carrito, producto_id, cantidad=1):
    if type(cantidad) is not int or cantidad < 1:
        raise ValueError("La cantidad debe ser un entero positivo.")
    _producto_y_precio(producto_id)
    carrito[producto_id] = carrito.get(producto_id, 0) + cantidad


def _verificar_articulo(carrito, producto_id):
    _producto_y_precio(producto_id)
    if producto_id not in carrito:
        raise ValueError("El producto no está en tu carrito.")


def aumentar_cantidad(carrito, producto_id):
    _verificar_articulo(carrito, producto_id)
    carrito[producto_id] += 1


def disminuir_cantidad(carrito, producto_id):
    _verificar_articulo(carrito, producto_id)
    if carrito[producto_id] == 1:
        raise ValueError("Para quitar la última unidad, usá Eliminar.")
    carrito[producto_id] -= 1


def eliminar_producto(carrito, producto_id):
    _verificar_articulo(carrito, producto_id)
    del carrito[producto_id]


def resumen(carrito):
    articulos = []
    total = Decimal("0.00")
    for producto_id, cantidad in carrito.items():
        producto, precio = _producto_y_precio(producto_id)
        subtotal = precio * cantidad
        articulos.append({
            "producto": producto,
            "precio": precio,
            "cantidad": cantidad,
            "subtotal": subtotal,
        })
        total += subtotal
    return articulos, sum(carrito.values()), total
