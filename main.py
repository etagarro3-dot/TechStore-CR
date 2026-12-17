import flet as ft

from frontend.inicio import pagina_inicio


def main(page: ft.Page):
    page.title = "TechStore"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#F6F8FC"
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.STRETCH
    page.add(pagina_inicio())


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.WEB_BROWSER, host="127.0.0.1", assets_dir="assets")
