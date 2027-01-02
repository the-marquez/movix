
from collections.abc import Callable
import flet as ft
from services.movie_service import create_movie


def build_movie_form_view(
    page: ft.Page,
    on_cancel: Callable[[], None],
    on_saved: Callable[[str], None],
) -> ft.Column:
    """Construye el formulario para registrar una nueva película."""
    title_input = ft.TextField(label="Título", max_length=100, autofocus=True)
    description_input = ft.TextField(
        label="Descripción",
        max_length=255,
        multiline=True,
        min_lines=3,
        max_lines=4,
    )
    rating_input = ft.TextField(
        label="Rating (1 - 10)",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=180,
    )

    def handle_save(_e: ft.ControlEvent) -> None:
        title = (title_input.value or "").strip()
        description = (description_input.value or "").strip()
        rating_raw = (rating_input.value or "").strip()

        title_input.error = "Ingresa un título" if not title else None
        description_input.error = "Ingresa una descripción" if not description else None

        rating = None
        if not rating_raw.isdigit() or not (1 <= int(rating_raw) <= 10):
            rating_input.error = "Número entre 1 y 10"
        else:
            rating_input.error = None
            rating = int(rating_raw)

        if not title or not description or rating is None:
            page.update()
            return

        create_movie(title=title, description=description, rating=rating)
        on_saved(title)

    return ft.Column(
        controls=[
            ft.Text("Nueva película", size=20, weight=ft.FontWeight.W_600),
            title_input,
            description_input,
            rating_input,
            ft.Row(
                controls=[
                    ft.OutlinedButton("Cancelar", on_click=lambda _: on_cancel()),
                    ft.FilledButton("Guardar", icon=ft.Icons.SAVE, on_click=handle_save),
                ],
                alignment=ft.MainAxisAlignment.END,
                spacing=10,
            ),
        ],
        spacing=14,
        width=550,
    )
