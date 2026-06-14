"""
Controlador encargado de la gestión, lógica de negocio y persistencia de los tickets.
Maneja la lectura y escritura en el archivo JSON data/tickets.json.
"""
import json
import os
from app.models.ticket import Ticket

class TicketController:
    def __init__(self, ruta_json="data/tickets.json"):
        self.ruta_json = ruta_json
        self.tickets = []
        self.cargar_tickets()

    def cargar_tickets(self):
        """Carga e instancia los objetos Ticket desde el archivo JSON."""
        # Si el archivo no existe o está vacío, iniciamos la lista vacía
        if not os.path.exists(self.ruta_json) or os.path.getsize(self.ruta_json) == 0:
            self.tickets = []
            return

        with open(self.ruta_json, "r", encoding="utf-8") as f:
            datos = json.load(f)
            self.tickets = []
            for t in datos:
                # Reconstruimos la instancia del modelo Ticket
                ticket = Ticket(
                    id_ticket=t["id_ticket"],
                    creador=t["creador"],
                    categoria=t["categoria"],
                    descripcion=t["descripcion"],
                    prioridad=t["prioridad"]
                )
                # Conservamos el estado guardado en el JSON
                ticket.estado = t["estado"]
                ticket.tecnico_asignado = t["tecnico_asignado"]
                ticket.resolucion = t["resolucion"]
                ticket.fecha_creacion = t["fecha_creacion"]
                self.tickets.append(ticket)

    def guardar_tickets(self):
        """Convierte la lista de objetos Ticket en datos JSON y los almacena."""
        datos_a_guardar = []
        for t in self.tickets:
            # Convertimos el objeto en un diccionario estándar para JSON
            datos_a_guardar.append({
                "id_ticket": t.id_ticket,
                "creador": t.creador,
                "categoria": t.categoria,
                "descripcion": t.descripcion,
                "prioridad": t.prioridad,
                "estado": t.estado,
                "fecha_creacion": t.fecha_creacion,
                "tecnico_asignado": t.tecnico_asignado,
                "resolucion": t.resolucion
            })
        
        # Asegurar que exista la carpeta data antes de guardar
        os.makedirs(os.path.dirname(self.ruta_json), exist_ok=True)
        
        with open(self.ruta_json, "w", encoding="utf-8") as f:
            json.dump(datos_a_guardar, f, indent=4, ensure_ascii=False)

    def crear_nuevo_ticket(self, creador, categoria, descripcion, prioridad="Media"):
        """Instancia un nuevo ticket con un ID correlativo, lo guarda y lo persiste."""
        nuevo_id = len(self.tickets) + 1
        nuevo_ticket = Ticket(nuevo_id, creador, categoria, descripcion, prioridad)
        self.tickets.append(nuevo_ticket)
        self.guardar_tickets()
        return nuevo_ticket

    def listar_tickets_por_usuario(self, username):
        """Retorna únicamente los tickets creados por un empleado específico."""
        return [t for t in self.tickets if t.creador == username]

    def listar_todos_los_tickets(self):
        """Retorna la lista completa de tickets (uso exclusivo de Soporte IT)."""
        return self.tickets