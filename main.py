"""
Punto de entrada principal del sistema de Mesa de Ayuda (Help Desk).
Coordina el flujo interactivo uniendo Modelos, Vistas y Controladores (MVC).
"""
import sys
from app.controllers.auth_controller import AuthController
from app.controllers.ticket_controller import TicketController
from app.controllers.reporte_controller import ReporteController

from app.views.login_view import LoginView
from app.views.ticket_view import TicketView
from app.views.soporte_view import SoporteView
from app.views.reporte_view import ReporteView

def ejecutar_flujo_empleado(usuario_activo, t_controller, t_view):
    """Maneja el ciclo operativo de opciones para el rol de Empleado."""
    while True:
        opcion = t_view.menu_empleado(usuario_activo.nombre)
        
        if opcion == "1":
            # Reportar nuevo ticket
            categoria, descripcion, prioridad = t_view.solicitar_datos_ticket()
            nuevo_ticket = t_controller.crear_nuevo_ticket(
                creador=usuario_activo.username,
                categoria=categoria,
                descripcion=descripcion,
                prioridad=prioridad
            )
            t_view.mostrar_exito_creacion(nuevo_ticket.id_ticket)
            
        elif opcion == "2":
            # Consultar mis tickets
            mis_tickets = t_controller.listar_tickets_por_usuario(usuario_activo.username)
            t_view.mostrar_tabla_tickets(mis_tickets, titulo=f"Mis Solicitudes - {usuario_activo.nombre}")
            input("\nPresione Enter para continuar...")
            
        elif opcion == "3":
            # Cerrar sesión
            break

def ejecutar_flujo_soporte(usuario_activo, t_controller, t_view, s_view, r_controller, r_view):
    """Maneja el ciclo operativo de opciones para el rol de Técnico de Soporte IT."""
    while True:
        opcion = s_view.menu_soporte(usuario_activo.nombre)
        
        if opcion == "1":
            # Visualizar la consola global de incidentes
            todos_tickets = t_controller.listar_todos_los_tickets()
            t_view.mostrar_tabla_tickets(todos_tickets, titulo="CONSOLA GLOBAL DE TICKETS - SOPORTE IT")
            input("\nPresione Enter para continuar...")
            
        elif opcion == "2":
            # Asignarse un ticket abierto
            id_t = s_view.solicitar_id_ticket("asignarse")
            # Buscamos el ticket en la lista global del controlador
            ticket = next((t for t in t_controller.listar_todos_los_tickets() if str(t.id_ticket) == id_t), None)
            
            if ticket:
                mensaje, exito = usuario_activo.asignar_ticket(ticket)
                t_controller.guardar_tickets() # Sincronizamos cambios en el JSON
                s_view.mostrar_mensaje_estado(mensaje, exito)
            else:
                s_view.mostrar_mensaje_estado("❌ Error: El ID del ticket ingresado no existe.", exito=False)
            input("\nPresione Enter para continuar...")
            
        elif opcion == "3":
            # Resolver un ticket asignado
            id_t = s_view.solicitar_id_ticket("resolver")
            ticket = next((t for t in t_controller.listar_todos_los_tickets() if str(t.id_ticket) == id_t), None)
            
            if ticket:
                solucion = s_view.solicitar_solucion()
                mensaje, exito = usuario_activo.resolver_ticket(ticket, solucion)
                t_controller.guardar_tickets() # Sincronizamos cambios en el JSON
                s_view.mostrar_mensaje_estado(mensaje, exito)
            else:
                s_view.mostrar_mensaje_estado("❌ Error: El ID del ticket ingresado no existe.", exito=False)
            input("\nPresione Enter para continuar...")
            
        elif opcion == "4":
            # Generar reporte estadístico gráfico
            r_view.mostrar_notificacion_generando()
            ruta_grafica = "docs/capturas/reporte_estados.png"
            r_controller.generar_grafico_estados(ruta_grafica)
            r_view.mostrar_exito_reporte(ruta_grafica)
            input("\nPresione Enter para continuar...")
            
        elif opcion == "5":
            # Cerrar sesión
            break

def main():
    """Inicializador central de capas del sistema."""
    # 1. Inicializar todos los controladores con su persistencia JSON
    auth_controller = AuthController()
    ticket_controller = TicketController()
    reporte_controller = ReporteController(ticket_controller)
    
    # 2. Inicializar las vistas interactuables
    login_view = LoginView()
    ticket_view = TicketView()
    soporte_view = SoporteView()
    reporte_view = ReporteView()
    
    while True:
        login_view.mostrar_bienvenida()
        opcion = login_view.menu_inicio()
        
        if opcion == "1":
            # Flujo de autenticación
            username, password = login_view.solicitar_credentials() if hasattr(login_view, 'solicitar_credentials') else login_view.solicitar_credenciales()
            usuario_autenticado = auth_controller.iniciar_sesion(username, password)
            
            if usuario_autenticado:
                # Derivación jerárquica de menús basada en el Rol Polimórfico
                if usuario_autenticado.rol == "Empleado":
                    ejecutar_flujo_empleado(usuario_autenticado, ticket_controller, ticket_view)
                elif usuario_autenticado.rol == "SoporteIT":
                    ejecutar_flujo_soporte(usuario_autenticado, ticket_controller, ticket_view, soporte_view, reporte_controller, reporte_view)
            else:
                login_view.mostrar_error_autenticacion()
                input("\nPresione Enter para reintentar...")
                
        elif opcion == "2":
            login_view.mostrar_despedida()
            sys.exit()
        else:
            print("⚠️ Opción no válida. Intente de nuevo.")
            input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()