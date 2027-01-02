from collections.abc import Callable
import flet as ft
from models import Movie
from services.movie_service import create_movie, update_movie


def build_movie_form_view(
    page: ft.Page,
    on_cancel: Callable[[], None],
    on_saved: Callable[[str], None],
    movie: Movie | None = None,
) -> ft.Column:
    """Formulario reutilizable para crear o editar una película."""
    is_editing = movie is not None

    title_input = ft.TextField(
        label="Título",
        value=movie.title if is_editing else "",
        max_length=100,
        autofocus=True,
    )
    description_input = ft.TextField(
        label="Descripción",
        value=movie.description if is_editing else "",
        max_length=255,
        multiline=True,
        min_lines=3,
        max_lines=4,
    )
    rating_input = ft.TextField(
        label="Rating (1 - 10)",
        value=str(movie.rating) if is_editing else "",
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

        if is_editing:
            update_movie(movie.id, title=title, description=description, rating=rating)
            on_saved(f"Película '{title}' actualizada.")
        else:
            create_movie(title=title, description=description, rating=rating)
            on_saved(f"Película '{title}' agregada.")

    return ft.Column(
        controls=[
            ft.Text(
                "Editar película" if is_editing else "Nueva película",
                size=20,
                weight=ft.FontWeight.W_600,
            ),
            title_input,
            description_input,
            rating_input,
            ft.Row(
                controls=[
                    ft.OutlinedButton("Cancelar", on_click=lambda _: on_cancel()),
                    ft.FilledButton(
                        "Actualizar" if is_editing else "Guardar",
                        icon=ft.Icons.SAVE,
                        on_click=handle_save,
                    ),
                ],
                alignment=ft.MainAxisAlignment.END,
                spacing=10,
            ),
        ],
        spacing=14,
        width=550,
    )
