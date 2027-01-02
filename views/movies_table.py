from collections.abc import Callable
import flet as ft
from models import Movie
from services.movie_service import get_all_movies


def build_movies_table_view(
    on_add: Callable[[], None],
    on_edit: Callable[[Movie], None],
    on_delete: Callable[[Movie], None],
) -> ft.Column:
    """Construye la vista principal con el listado de películas."""
    movies = get_all_movies()

    table = ft.DataTable(
        columns=[
            ft.DataColumn(label=ft.Text("ID"), numeric=True),
            ft.DataColumn(label=ft.Text("Título")),
            ft.DataColumn(label=ft.Text("Descripción")),
            ft.DataColumn(label=ft.Text("Rating"), numeric=True),
            ft.DataColumn(label=ft.Text("Acciones")),
        ],
        rows=[
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(movie.id))),
                    ft.DataCell(ft.Text(movie.title, weight=ft.FontWeight.W_500)),
                    ft.DataCell(
                        ft.Text(
                            movie.description,
                            width=280,
                            max_lines=2,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        )
                    ),
                    ft.DataCell(ft.Text(f"{movie.rating}/10")),
                    ft.DataCell(
                        ft.Row(
                            controls=[
                                ft.IconButton(
                                    icon=ft.Icons.EDIT,
                                    tooltip="Editar",
                                    on_click=lambda _, m=movie: on_edit(m),
                                ),
                                ft.IconButton(
                                    icon=ft.Icons.DELETE,
                                    icon_color=ft.Colors.RED_400,
                                    tooltip="Eliminar",
                                    on_click=lambda _, m=movie: on_delete(m),
                                ),
                            ],
                            spacing=0,
                        )
                    ),
                ]
            )
            for movie in movies
        ],
        column_spacing=20,
    )

    return ft.Column(
        controls=[
            ft.Row(
                controls=[
                    ft.Text("Listado de películas", size=18, weight=ft.FontWeight.W_600),
                    ft.FilledButton(
                        "Agregar película",
                        icon=ft.Icons.ADD,
                        on_click=lambda _: on_add(),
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
