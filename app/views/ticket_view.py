"""
Módulo encargado de la interfaz para los Empleados.
Permite registrar incidentes y visualizar el estado de sus tickets en tablas.
"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

class TicketView:
    def __init__(self):
        # Inicializamos rich para pintar en consola
        self.console = Console()

    def menu_empleado(self, nombre_empleado):
        """Muestra el panel de control exclusivo para el rol de Empleado."""
        self.console.print(Panel(f"[bold green]SESIÓN ACTIVA - EMPLEADO:[/bold green] {nombre_empleado}"))
        print("1. Reportar nuevo ticket (Crear Incidencia)")
        print("2. Consultar el estado de mis tickets")
        print("3. Cerrar Sesión")
        return input("\nSeleccione una opción: ").strip()

    def solicitar_datos_ticket(self):
        """Captura los datos necesarios para reportar un problema técnico."""
        self.console.print("\n[bold cyan]=== REGISTRO DE NUEVA INCIDENCIA ===[/bold cyan]")
        categoria = input("Categoría (Ej: Hardware, Software, Redes, Impresoras): ").strip()
        descripcion = input("Descripción detallada de la falla: ").strip()
        prioridad = input("Prioridad (Baja, Media, Alta): ").strip()
        # CORREGIDO: Usamos 'prioridad' que es la variable correcta
        return categoria, descripcion, prioridad if prioridad else "Media"

    def mostrar_tabla_tickets(self, lista_tickets, titulo="Mis Tickets Registrados"):
        """Construye una tabla limpia y ordenada con la librería rich."""
        if not lista_tickets:
            self.console.print("[bold yellow]⚠️ No tienes tickets registrados en este momento.[/bold yellow]")
            return

        # Creamos la estructura de la tabla con estilos
        tabla = Table(title=titulo, show_header=True, header_style="bold blue")
        tabla.add_column("ID", justify="center", style="cyan")
        tabla.add_column("Categoría", style="yellow")
        tabla.add_column("Descripción", max_width=40)
        tabla.add_column("Prioridad", justify="center")
        tabla.add_column("Estado", justify="center")
        tabla.add_column("Técnico Asignado", style="green")

        for t in lista_tickets:
            # Color condicional según el estado actual del ticket
            color_estado = "green" if t.estado == "Resuelto" else "yellow" if t.estado == "En Progreso" else "red"
            tecnico = t.tecnico_asignado if t.tecnico_asignado else "Sin asignar"
            
            tabla.add_row(
                str(t.id_ticket),
                t.categoria,
                t.descripcion,
                t.prioridad,
                f"[{color_estado}]{t.estado}[/{color_estado}]",
                tecnico
            )
        self.console.print(tabla)

    def mostrar_exito_creacion(self, id_ticket):
        """Mensaje de confirmación al guardar un ticket."""
        self.console.print(f"[bold green]✔ Ticket #{id_ticket} creado e ingresado al sistema exitosamente.[/bold green]")