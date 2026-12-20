import flet as ft

from backend import carrito
from frontend.catalogo import CATALOGO_PRODUCTOS


AZUL = "#2255E9"
TINTA = "#101B36"
GRIS = "#58657C"
BORDE = "#E1E7F0"
BLANCO = "#FFFFFF"
ANCHO_MAXIMO = 1320

CATEGORIAS = [
    ("Celulares", ft.Icons.PHONE_IPHONE_ROUNDED),
    ("Laptops", ft.Icons.LAPTOP_MAC_ROUNDED),
    ("Audio", ft.Icons.HEADPHONES_ROUNDED),
    ("Relojes", ft.Icons.WATCH_OUTLINED),
    ("Gaming", ft.Icons.SPORTS_ESPORTS_OUTLINED),
    ("Accesorios", ft.Icons.CABLE_ROUNDED),
]


def encabezado(boton_carrito):
    marca = ft.Row(
        [
            ft.Container(
                # Logotipo: reemplazá este rayo por ft.Image para usar tu marca.
                ft.Icon(ft.Icons.BOLT_ROUNDED, color=BLANCO, size=29),
                bgcolor=AZUL, border_radius=11, padding=4,
            ),
            ft.Text("TechStore", size=25, weight=ft.FontWeight.W_800, color=TINTA,
                    style=ft.TextStyle(letter_spacing=-1)),
        ],
        tight=True, spacing=7,
    )
    navegacion = ft.Row(
        [
            ft.Text("Inicio", color=AZUL, weight=ft.FontWeight.BOLD),
            ft.Text("Productos", color=TINTA),
            ft.Text("Ofertas", color=TINTA),
        ],
        tight=True, spacing=22,
    )
    buscador = ft.Container(
        ft.Row([
            ft.Icon(ft.Icons.SEARCH_ROUNDED, size=21, color=GRIS),
            ft.Text("Buscar productos", color=GRIS, expand=True, max_lines=1,
                    overflow=ft.TextOverflow.ELLIPSIS),
        ]),
        expand=True, bgcolor="#F3F6FB", border_radius=24,
        padding=ft.Padding.symmetric(horizontal=15, vertical=11),
    )
    barra = ft.ResponsiveRow(
        [
            ft.Row([marca, navegacion], col={"xs": 12, "lg": 6}, wrap=True,
                   spacing=40, run_spacing=12),
            ft.Row([
                buscador,
                ft.Icon(ft.Icons.PERSON_OUTLINE_ROUNDED, color=TINTA, size=26),
                boton_carrito,
            ], col={"xs": 12, "lg": 6}, spacing=18),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        run_spacing=14,
    )
    return ft.Container(
        ft.Container(barra, width=ANCHO_MAXIMO),
        bgcolor=BLANCO, alignment=ft.Alignment.CENTER,
        border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
        padding=ft.Padding.symmetric(horizontal=20, vertical=17),
    )


def banner(ver_producto):
    mensaje = ft.Column(
        [
            ft.Row([
                ft.Icon(ft.Icons.GRAPHIC_EQ_ROUNDED, size=21, color="#8FEAFF"),
                ft.Text("SONORA MAX", size=12, weight=ft.FontWeight.BOLD,
                        color="#B4F1FF", style=ft.TextStyle(letter_spacing=2)),
            ], spacing=8),
            ft.Text("Tu música,\nsin límites.", color=BLANCO, size=48,
                    weight=ft.FontWeight.W_800, style=ft.TextStyle(height=1.05, letter_spacing=-1.5)),
            ft.Text("Audífonos inalámbricos con cancelación de ruido.",
                    size=16, color="#E0EAFF"),
            ft.Container(
                ft.Row([
                    ft.Text("Ver producto", weight=ft.FontWeight.BOLD, color=TINTA),
                    ft.Icon(ft.Icons.ARROW_FORWARD_ROUNDED, size=18, color=TINTA),
                ], tight=True, spacing=12),
                margin=ft.Margin.only(top=6), bgcolor=BLANCO, border_radius=24,
                padding=ft.Padding.symmetric(horizontal=21, vertical=13),
                on_click=ver_producto,
            ),
        ],
        spacing=15, tight=True,
    )
    # Los círculos concéntricos enmarcan la imagen sin tapar el texto.
    alto = 340
    aros = [
        ft.Container(
            width=diametro, height=diametro, top=(alto - diametro) / 2,
            shape=ft.BoxShape.CIRCLE, border=ft.Border.all(1, "#32FFFFFF"),
            bgcolor="#0DFFFFFF",
        )
        for diametro in (510, 408, 306)
    ]
    imagen = ft.Stack(
        [
            *aros,
            # Banner principal: cambiá src y la descripción en semantics_label.
            ft.Image(src="images/audifonos.png", height=298, fit=ft.BoxFit.CONTAIN,
                     semantics_label="Audífonos Sonora Max en color plata"),
        ],
        height=alto, alignment=ft.Alignment.CENTER, col={"xs": 12, "md": 6},
    )
    return ft.Container(
        ft.ResponsiveRow(
            [
                ft.Container(mensaje, col={"xs": 12, "md": 6},
                             padding=ft.Padding.symmetric(horizontal=28, vertical=30)),
                imagen,
            ],
            spacing=0, run_spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT, end=ft.Alignment.CENTER_RIGHT,
            colors=["#091B49", "#143CA8", "#2966F5", "#163BBB"],
            stops=[0, 0.45, 0.76, 1],
        ),
        border_radius=24, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )


def categorias(filtrar, ver_todos):
    opciones = [("Ver todos", ft.Icons.GRID_VIEW_ROUNDED), *CATEGORIAS]
    return ft.ResponsiveRow(
        [
            ft.Container(
                ft.Row([
                    ft.Icon(icono, color=AZUL, size=23),
                    ft.Text(nombre, size=14, color=TINTA, weight=ft.FontWeight.W_600),
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=8, wrap=True),
                col=1,
                bgcolor=BLANCO, border=ft.Border.all(1, BORDE), border_radius=14,
                padding=ft.Padding.symmetric(vertical=17),
                data=nombre, on_click=ver_todos if nombre == "Ver todos" else filtrar,
            )
            for nombre, icono in opciones
        ],
        columns={"xs": 2, "sm": 3, "lg": len(opciones)},
        spacing=12, run_spacing=12,
    )


def tarjeta_producto(producto, accion):
    nombre = producto["nombre"]
    precio = f"₡{producto['precio']:,.0f}".replace(",", ".")
    etiqueta = producto["etiqueta"]
    if not etiqueta and producto["descuento"]:
        etiqueta = f"−{producto['descuento']} %"
    cabecera = ft.Row(
        [
            ft.Container(
                ft.Text(etiqueta or "", color=AZUL, size=12, weight=ft.FontWeight.BOLD),
                bgcolor="#EAF0FF" if etiqueta else None, border_radius=9,
                padding=ft.Padding.symmetric(horizontal=10, vertical=5),
            ),
            ft.Icon(ft.Icons.FAVORITE_BORDER_ROUNDED, size=21, color=GRIS),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )
    compra = ft.Row(
        [
            ft.Text(precio, size=21, weight=ft.FontWeight.BOLD, color=TINTA),
            ft.Container(
                ft.Icon(ft.Icons.ADD_SHOPPING_CART_ROUNDED, color=BLANCO, size=20),
                padding=10, bgcolor=AZUL, border_radius=12,
                tooltip="Agregar al carrito",
                on_click=accion(carrito.agregar_producto, producto["id"]),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN, wrap=True,
    )
    return ft.Container(
        ft.Column(
            [
                cabecera,
                ft.Container(
                    ft.Image(src=producto["imagen"], fit=ft.BoxFit.CONTAIN,
                             height=156, semantics_label=nombre,
                             error_content=ft.Icon(ft.Icons.IMAGE_OUTLINED, size=60, color=GRIS)),
                    alignment=ft.Alignment.CENTER, height=184,
                ),
                ft.Text(nombre, size=18, weight=ft.FontWeight.BOLD, color=TINTA),
                ft.Text(producto["descripcion"], size=13, color=GRIS),
                ft.Container(compra, margin=ft.Margin.only(top=9)),
            ],
            spacing=5, tight=True,
        ),
        col={"xs": 12, "sm": 6, "lg": 3}, padding=18,
        bgcolor=BLANCO, border=ft.Border.all(1, BORDE), border_radius=18,
    )


def formato_colones(importe):
    entero, decimales = f"{importe:,.2f}".split(".")
    return f"₡{entero.replace(',', '.')},{decimales}"


def fila_carrito(articulo, accion):
    producto = articulo["producto"]
    producto_id = producto["id"]
    cantidad = articulo["cantidad"]
    detalle = ft.Row([
        ft.Image(src=producto["imagen"], width=52, height=52, fit=ft.BoxFit.CONTAIN,
                 error_content=ft.Icon(ft.Icons.IMAGE_OUTLINED, color=GRIS)),
        ft.Column([
            ft.Text(producto["nombre"], color=TINTA, weight=ft.FontWeight.BOLD),
            ft.Text(f'{formato_colones(articulo["precio"])} por unidad', color=GRIS, size=13),
        ], expand=True, spacing=2),
    ])
    botones = ft.Row([
        ft.IconButton(icon=ft.Icons.REMOVE_ROUNDED, icon_color=AZUL, tooltip="Disminuir",
                      disabled=cantidad == 1, on_click=accion(carrito.disminuir_cantidad, producto_id)),
        ft.Text(str(cantidad), color=TINTA, weight=ft.FontWeight.BOLD),
        ft.IconButton(icon=ft.Icons.ADD_ROUNDED, icon_color=AZUL, tooltip="Aumentar",
                      on_click=accion(carrito.aumentar_cantidad, producto_id)),
        ft.IconButton(icon=ft.Icons.DELETE_OUTLINE_ROUNDED, icon_color=GRIS, tooltip="Eliminar",
                      on_click=accion(carrito.eliminar_producto, producto_id)),
    ], tight=True, spacing=3)
    subtotal = ft.Text(f'Subtotal {formato_colones(articulo["subtotal"])}',
                       color=TINTA, weight=ft.FontWeight.W_600)
    return ft.Container(
        ft.Column([
            detalle,
            ft.Row([botones, subtotal], wrap=True, alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ], tight=True, spacing=4),
        border=ft.Border(bottom=ft.BorderSide(1, BORDE)),
        padding=ft.Padding.only(bottom=10),
    )


def crear_carrito():
    # Se crea una vez por sesión. Las dos secciones comparten solo ID y cantidades.
    cantidades = {}
    contador = ft.Badge(label="0", bgcolor=AZUL, text_color=BLANCO)
    filas = ft.Column(tight=True, spacing=14)
    aviso = ft.Text(color=TINTA, visible=False)
    total = ft.Text(color=TINTA, size=18, weight=ft.FontWeight.BOLD)
    dialogo = ft.AlertDialog(
        title=ft.Text("Tu carrito", color=TINTA, weight=ft.FontWeight.BOLD),
        content=ft.Column([aviso, filas], width=420, tight=True),
        scrollable=True, bgcolor=BLANCO, inset_padding=16,
        actions=[
            total,
            ft.TextButton(ft.Text("Cerrar", color=AZUL), on_click=lambda e: e.page.pop_dialog()),
        ],
        actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    def actualizar(evento, operacion=None, producto_id=None):
        # Al reconstruir las filas, el botón pulsado deja de pertenecer a la página.
        pagina = evento.page
        try:
            if operacion is not None:
                operacion(cantidades, producto_id)
            articulos, unidades, importe = carrito.resumen(cantidades)
        except ValueError as error:
            if dialogo.open:
                aviso.value = str(error)
                aviso.visible = True
                pagina.update(dialogo)
            else:
                pagina.show_dialog(ft.SnackBar(content=ft.Text(str(error))))
            return

        aviso.visible = False
        contador.label = str(unidades)
        total.value = f"Total {formato_colones(importe)}"
        filas.controls = [fila_carrito(articulo, accion) for articulo in articulos]
        if not articulos:
            filas.controls = [ft.Text("Tu carrito está vacío", color=GRIS)]

        if dialogo.open:
            pagina.update(boton, dialogo)
        else:
            pagina.update(boton)
            pagina.show_dialog(dialogo)

    def accion(operacion, producto_id):
        async def ejecutar(evento):
            actualizar(evento, operacion, producto_id)
        return ejecutar

    boton = ft.IconButton(
        icon=ft.Icons.SHOPPING_BAG_OUTLINED, icon_color=TINTA, icon_size=25,
        badge=contador, tooltip="Ver carrito", on_click=actualizar,
    )
    return boton, accion


def pagina_inicio():
    boton_carrito, accion = crear_carrito()
    clave_catalogo = ft.ScrollKey("todos_productos")
    id_producto_banner = 4
    clave_producto = ft.ScrollKey(f"producto_{id_producto_banner}")
    encabezado_seccion = ft.Text(
        "Productos destacados", size=25, color=TINTA,
        weight=ft.FontWeight.BOLD, style=ft.TextStyle(letter_spacing=-0.6),
    )
    destacados = [tarjeta_producto(p, accion) for p in CATALOGO_PRODUCTOS if p["destacado"]]
    productos = ft.ResponsiveRow(destacados, spacing=18, run_spacing=18)
    titulo_catalogo = ft.Container(
        ft.Text("Todos los productos", size=25, color=TINTA,
                weight=ft.FontWeight.BOLD, style=ft.TextStyle(letter_spacing=-0.6)),
        key=clave_catalogo, margin=ft.Margin.only(top=10),
    )
    catalogo = ft.ResponsiveRow(
        [tarjeta_producto(p, accion) for p in CATALOGO_PRODUCTOS],
        spacing=18, run_spacing=18,
    ) if CATALOGO_PRODUCTOS else ft.Text("No hay productos disponibles.", color=GRIS)

    def mostrar_seleccion(evento, titulo, seleccion):
        encabezado_seccion.value = titulo
        productos.controls = [tarjeta_producto(p, accion) for p in seleccion]
        titulo_catalogo.visible = catalogo.visible = False
        evento.page.update(contenido)

    def filtrar(evento):
        categoria = evento.control.data
        seleccion = [p for p in CATALOGO_PRODUCTOS if p["categoria"] == categoria]
        mostrar_seleccion(evento, categoria, seleccion)

    async def ver_todos(evento):
        if not catalogo.visible:
            encabezado_seccion.value = "Productos destacados"
            productos.controls = destacados
            titulo_catalogo.visible = catalogo.visible = True
            evento.page.update(contenido)
        await evento.page.scroll_to(scroll_key=clave_catalogo, duration=350)

    async def ver_producto(evento):
        for producto in CATALOGO_PRODUCTOS:
            if producto["id"] == id_producto_banner:
                mostrar_seleccion(evento, producto["nombre"], [producto])
                await evento.page.scroll_to(scroll_key=clave_producto, duration=350)
                return

    contenido = ft.Column(
        [
            banner(ver_producto),
            categorias(filtrar, ver_todos),
            ft.Container(encabezado_seccion, key=clave_producto, margin=ft.Margin.only(top=10)),
            productos,
            titulo_catalogo,
            catalogo,
        ],
        width=ANCHO_MAXIMO, spacing=20, tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    return ft.Column(
        [
            encabezado(boton_carrito),
            ft.Container(contenido, alignment=ft.Alignment.TOP_CENTER,
                         padding=ft.Padding.only(left=20, top=24, right=20, bottom=44)),
        ],
        spacing=0, tight=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
