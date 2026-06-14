"""
Módulo de pruebas unitarias para la gestión de tickets.
Cumple con los requisitos de pruebas válidas e inválidas.
"""
import pytest
from app.models.ticket import Ticket
from app.controllers.ticket_controller import TicketController

def test_crear_ticket_valido():
    """Prueba Válida 1: Verifica que un ticket se instancie con los datos correctos."""
    ticket = Ticket(101, "empleado_test", "Software", "Error al abrir Figma", "Alta")
    assert ticket.id_ticket == 101
    assert ticket.estado == "Abierto"
    assert ticket.prioridad == "Alta"

def test_controlador_agregar_ticket():
    """Prueba Válida 2: Verifica que el controlador asigne IDs correlativos y guarde el ticket."""
    # Usamos un archivo JSON temporal para no alterar los datos reales
    controlador = TicketController(ruta_json="data/tickets_test.json")
    controlador.tickets = []  # Inicializamos vacío para la prueba
    
    nuevo = controlador.crear_nuevo_ticket("weylis12", "Hardware", "Impresora atascada", "Media")
    
    assert len(controlador.tickets) == 1
    assert nuevo.id_ticket == 1
    assert nuevo.creador == "weylis12"

def test_resolver_ticket_vacio_invalido():
    """Prueba Inválida: El sistema debe lanzar un ValueError si se intenta resolver un ticket sin texto."""
    ticket = Ticket(102, "weylis12", "Redes", "Sin acceso a internet")
    
    with pytest.raises(ValueError):
        # Intentar pasar una solución vacía o con solo espacios en blanco
        ticket.resolver_ticket("   ")