"""
Módulo encargado de la interfaz de inicio de sesión y menús principales.
Utiliza la librería externa 'rich' para estilizar la consola.
"""
from rich.console import Console
from rich.panel import Panel

class LoginView:
    def __init__(self):
        # Inicializamos el objeto de la librería rich para hacer impresiones con estilo
        self.console = Console()

    def mostrar_bienvenida(self):
        """Muestra un panel elegante al abrir el sistema."""
        self.console.print(
            Panel(
                "[bold magenta]MESA DE AYUDA (HELP DESK)[/bold magenta]\n"
                "[italic white]TechSolutions S.A.S. - Gestión de Incidencias[/italic white]",
                title="[cyan]Bienvenidos[/cyan]",
                expand=False
            )
        )

    def menu_inicio(self):
        """Despliega el menú inicial del sistema."""
        self.console.print("\n[bold cyan]1.[/bold cyan] Iniciar Sesión")
        self.console.print("[bold cyan]2.[/bold cyan] Salir del Sistema")
        return input("\nSeleccione una opción: ").strip()

    def solicitar_credenciales(self):
        """Pide los datos de ingreso al usuario."""
        self.console.print("\n[bold yellow]=== CONTROL DE ACCESO ===[/bold yellow]")
        username = input("Nombre de usuario: ").strip()
        password = input("Contraseña: ").strip()
        return username, password

    def mostrar_error_autenticacion(self):
        """Notifica si las credenciales son incorrectas."""
        self.console.print("[bold red]❌ Error:[/bold red] Usuario o contraseña incorrectos. Intente nuevamente.")

    def mostrar_despedida(self):
        """Mensaje de cierre del programa."""
        self.console.print("[bold green]👋 Gracias por utilizar la Mesa de Ayuda. ¡Hasta pronto![/bold green]")