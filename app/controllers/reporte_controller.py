"""
Controlador encargado de generar los reportes estadísticos visuales de la Mesa de Ayuda.
Utiliza la librería externa matplotlib para cumplir con los requerimientos del proyecto.
"""
import os
import matplotlib.pyplot as plt

class ReporteController:
    def __init__(self, ticket_controller):
        # Recibimos el controlador de tickets para poder leer los datos actuales
        self.ticket_controller = ticket_controller

    def generar_grafico_estados(self, ruta_guardado="docs/capturas/reporte_estados.png"):
        """Genera y guarda un gráfico de barras basado en el estado de los tickets."""
        # 1. Obtener todos los tickets reales guardados en el sistema
        tickets = self.ticket_controller.listar_todos_los_tickets()
        
        # 2. Inicializar el conteo de los tres estados posibles
        estados = {"Abierto": 0, "En Progreso": 0, "Resuelto": 0}
        for t in tickets:
            if t.estado in estados:
                estados[t.estado] += 1

        # 3. Configurar y construir el gráfico con Matplotlib
        fig, ax = plt.subplots(figsize=(6, 4))
        
        # Definimos colores corporativos bonitos: Rojo para Abierto, Amarillo para En Progreso, Verde para Resuelto
        colores = ["#e74c3c", "#f39c12", "#2ecc71"]
        
        # Dibujar las barras de datos
        ax.bar(estados.keys(), estados.values(), color=colores)
        
        # Personalizar etiquetas y títulos de la gráfica
        ax.set_title("Desempeño de Soporte IT - Estado de Tickets", fontsize=12, fontweight='bold')
        ax.set_ylabel("Cantidad de Incidencias")
        ax.set_xlabel("Estados de las Solicitudes")
        
        # 4. Asegurar que la carpeta de destino exista antes de guardar la imagen
        os.makedirs(os.path.dirname(ruta_guardado), exist_ok=True)
        
        # 5. Guardar la figura como una imagen PNG y cerrar el proceso técnico
        plt.savefig(ruta_guardado, bbox_inches='tight')
        plt.close()