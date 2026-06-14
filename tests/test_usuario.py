import pytest
from app.models.usuario import Empleado
from app.models.ticket import Ticket

def test_creacion_usuario_valido():
    """Prueba Válida 1: Verifica el correcto registro del empleado."""
    empleado = Empleado("weylis12", "secure123", "Weylis Solano")
    assert empleado.username == "weylis12"
    assert empleado.rol == "Empleado"
    assert empleado.verificar_password("secure123") is True

def test_cambio_estado_ticket():
    """Prueba Válida 2: Verifica el flujo lógico de estados de un ticket."""
    ticket = Ticket(1, "weylis12", "Redes", "No hay internet en la oficina")
    assert ticket.estado == "Abierto"
    
    ticket.asignar_tecnico("tecnico_juan")
    assert ticket.estado == "En Progreso"
    assert ticket.tecnico_asignado == "tecnico_juan"

def test_prioridad_ticket_invalida():
    """Prueba Inválida: El sistema debe arrojar ValueError ante una prioridad errónea."""
    with pytest.raises(ValueError):
        # Intentar crear un ticket con prioridad inexistente
        Ticket(2, "weylis12", "Software", "Fallo en Figma", prioridad="Urgente")