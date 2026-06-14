"""
Módulo encargado de notificar la exportación de reportes estadísticos.
Utiliza la librería 'rich' para la salida estilizada.
"""
from rich.console import Console

class ReporteView:
    def __init__(self):
        # Inicializamos rich para dar avisos con formato en la terminal
        self.console = Console()

    def mostrar_notificacion_generando(self):
        """Muestra una alerta informativa indicando que se procesan las métricas."""
        self.console.print("[bold yellow]📊 Procesando métricas y generando gráfico estadístico de rendimiento...[/bold yellow]")

    def mostrar_exito_reporte(self, ruta):
        """Notifica que el archivo de imagen del reporte se guardó correctamente."""
        self.console.print(f"[bold green]📊 ¡Reporte gráfico exportado con éxito en '{ruta}'![/bold green]")