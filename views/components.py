
import flet as ft


def show_toast(page: ft.Page, message: str, is_error: bool = False) -> None:
    """Muestra una notificación temporal en la parte inferior."""
    page.overlay.clear()
    page.overlay.append(
        ft.SnackBar(
            content=ft.Text(message, color=ft.Colors.WHITE),
            bgcolor=ft.Colors.RED_600 if is_error else ft.Colors.GREEN_600,
            open=True,
        )
    )
    page.update()


def build_header(page: ft.Page) -> ft.Row:
    """Construye el encabezado superior con logo y selector de tema."""

    def toggle_theme(_e: ft.ControlEvent) -> None:
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
            theme_button.icon = ft.Icons.DARK_MODE
            theme_button.tooltip = "Cambiar a modo oscuro"
        else:
            page.theme_mode = ft.ThemeMode.DARK
            theme_button.icon = ft.Icons.LIGHT_MODE
            theme_button.tooltip = "Cambiar a modo claro"
        page.update()

    theme_button = ft.IconButton(
        icon=ft.Icons.LIGHT_MODE,
        tooltip="Cambiar a modo claro",
        on_click=toggle_theme,
    )

    return ft.Row(
        controls=[
            ft.Row(
                controls=[
                    ft.Icon(ft.Icons.MOVIE, size=36),
                    ft.Text("Movix", size=28, weight=ft.FontWeight.BOLD),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            theme_button,
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )
