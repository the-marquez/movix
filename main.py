
import flet as ft

def main(page: ft.Page):
    
    page.title = "Movix"
    page.window.width = 720
    page.window.height = 500
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.padding = 15
    
    # Fila para el ícono y el título
    header = ft.Row(
        controls=[
            ft.Icon( ft.Icons.MOVIE, size=40 ),
            ft.Text( "Movix", size=30, weight= ft.FontWeight.BOLD )
        ],
        alignment = ft.MainAxisAlignment.CENTER,
        vertical_alignment = ft.CrossAxisAlignment.CENTER,
    )
    
    # Subtítulo
    subtitle = ft.Text( 
            "Aplicación de Películas 'Movix' con Flet y MySQL.",
            size=18,
            text_align=ft.TextAlign.CENTER,
    )
    
    # Columna principal que ocupa toda la ventana y centra su contenido
    content = ft.Column(
        controls = [ header, subtitle ],
        alignment = ft.MainAxisAlignment.CENTER,
        horizontal_alignment= ft.CrossAxisAlignment.CENTER,
        spacing = 10,
        expand = True
    )
    
    page.add( content )

if __name__ == '__main__':
    ft.run( main )
