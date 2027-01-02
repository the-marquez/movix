from collections.abc import Callable
import flet as ft
from services.movie_service import get_all_movies


def build_movies_table_view(on_add_click: Callable[[], None]) -> ft.Column:
    """Construye la vista principal con el listado de películas."""
    movies = get_all_movies()

    table = ft.DataTable(
        columns=[
            ft.DataColumn(label=ft.Text("ID"), numeric=True),
            ft.DataColumn(label=ft.Text("Título")),
            ft.DataColumn(label=ft.Text("Descripción")),
            ft.DataColumn(label=ft.Text("Rating"), numeric=True),
        ],
        rows=[
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(movie.id))),
                    ft.DataCell(ft.Text(movie.title, weight=ft.FontWeight.W_500)),
                    ft.DataCell(
                        ft.Text(
                            movie.description,
                            width=360,
                            max_lines=2,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        )
                    ),
                    ft.DataCell(ft.Text(f"{movie.rating}/10")),
                ]
            )
            for movie in movies
        ],
        column_spacing=24,
    )

    return ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.Text("Listado de películas", size=18, weight=ft.FontWeight.W_600),
                    ft.FilledButton(
                        "Agregar película",
                        icon=ft.Icons.ADD,
                        on_click=lambda _: on_add_click(),
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.Column(
                controls=[table],
                scroll=ft.ScrollMode.AUTO,
                expand=True,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            ),
        ],
        spacing=12,
        expand=True,
    )
