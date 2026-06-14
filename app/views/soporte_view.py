"""
Módulo encargado de la interfaz para el Personal de Soporte IT.
Maneja las pantallas para gestionar, asignar y resolver incidentes técnicos.
"""
from rich.console import Console
from rich.panel import Panel

class SoporteView:
    def __init__(self):
        # Inicializamos rich para darle estilo a la consola del técnico
        self.console = Console()

    def menu_soporte(self, nombre_tecnico):
        """Despliega el panel de control operativo para los miembros de TI."""
        self.console.print(Panel(f"[bold blue]SESIÓN ACTIVA - SOPORTE IT:[/bold blue] {nombre_tecnico}"))
        print("1. Visualizar todos los tickets del sistema")
        print("2. Asignarse un ticket abierto")
        print("3. Resolver un ticket asignado")
        print("4. Generar reporte estadístico gráfico")
        print("5. Cerrar Sesión")
        return input("\nSeleccione una opción: ").strip()

    def solicitar_id_ticket(self, accion):
        """Pide el ID del ticket para realizar una acción (asignar o resolver)."""
        return input(f"\nIngrese el ID del ticket que desea {accion}: ").strip()

    def solicitar_solucion(self):
        """Captura la solución técnica que aplicó el técnico."""
        print("\n[bold yellow]=== REGISTRO DE RESOLUCIÓN ===[/bold yellow]")
        return input("Escriba la solución técnica aplicada: ").strip()

    def mostrar_mensaje_estado(self, mensaje, exito=True):
        """Muestra un mensaje de éxito o de error estilizado."""
        color = "green" if exito else "red"
        self.console.print(f"[{color}]{mensaje}[/{color}]")