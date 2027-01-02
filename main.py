import flet as ft
from models import Movie
from services.movie_service import delete_movie
from views import (
    build_header,
    build_movie_form_view,
    build_movies_table_view,
    show_toast,
)


def main(page: ft.Page):
    page.title = "Movix"
    page.window.width = 960
    page.window.height = 560
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    body = ft.Container(expand=True)

    def show_table(toast_msg: str | None = None) -> None:
        body.content = build_movies_table_view(
            on_add=lambda: show_form(None),
            on_edit=show_form,
            on_delete=confirm_delete,
        )
        if toast_msg:
            show_toast(page, toast_msg)
        else:
            page.update()

    def show_form(movie: Movie | None = None) -> None:
        body.content = build_movie_form_view(
            page=page,
            movie=movie,
            on_cancel=show_table,
            on_saved=show_table,
        )
        page.update()

    def confirm_delete(movie: Movie) -> None:
        def close_dialog(_e: ft.ControlEvent) -> None:
            dialog.open = False
            page.update()

        def do_delete(_e: ft.ControlEvent) -> None:
            dialog.open = False
            delete_movie(movie.id)
            show_table(f"Película '{movie.title}' eliminada.")

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Confirmar eliminación"),
            content=ft.Text(f"¿Seguro que deseas eliminar '{movie.title}'?"),
            actions=[
                ft.TextButton("Cancelar", on_click=close_dialog),
                ft.FilledButton(
                    "Eliminar",
                    bgcolor=ft.Colors.RED_600,
                    color=ft.Colors.WHITE,
                    on_click=do_delete,
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
            open=True,
        )
        page.overlay.clear()
        page.overlay.append(dialog)
        page.update()

    page.add(
        ft.Column(
            controls=[build_header(page), ft.Divider(), body],
            expand=True,
            spacing=10,
        )
    )
    show_table()


if __name__ == "__main__":
    ft.run(main)
