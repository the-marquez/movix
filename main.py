
import flet as ft

from views import (
    build_header,
    build_movie_form_view,
    build_movies_table_view,
    show_toast,
)


def main(page: ft.Page):
    page.title = "Movix"
    page.window.width = 900
    page.window.height = 560
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    body = ft.Container(expand=True)

    def show_table_view() -> None:
        body.content = build_movies_table_view(on_add_click=show_form_view)
        page.update()

    def show_form_view() -> None:
        def handle_saved(title: str) -> None:
            show_table_view()
            show_toast(page, f"Película '{title}' agregada correctamente.")

        body.content = build_movie_form_view(
            page=page,
            on_cancel=show_table_view,
            on_saved=handle_saved,
        )
        page.update()

    page.add(
        ft.Column(
            controls=[ build_header(page), ft.Divider(), body ],
            expand=True,
            spacing=10,
        )
    )
    show_table_view()


if __name__ == "__main__":
    ft.run(main)
