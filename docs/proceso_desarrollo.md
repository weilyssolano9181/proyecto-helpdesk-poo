# Documentación del Proceso de Desarrollo

## 1. Idea inicial
El proyecto nace de la necesidad de optimizar la gestión de incidentes tecnológicos dentro de una empresa. Se buscó diseñar un sistema de Mesa de Ayuda (Help Desk) que reemplace los reportes informales por un flujo estructurado de seguimiento de problemas de IT.

## 2. Análisis del problema
El sistema está diseñado para dos tipos de usuarios:
- **Empleados:** Necesitan una vía rápida para reportar fallas en sus equipos o software sin conocer tecnicismos.
- **Técnicos de Soporte:** Requieren una consola centralizada para ver solicitudes, asignarse tareas prioritarias y registrar soluciones eficientes.

## 3. Diseño de la solución
Se implementó una arquitectura MVC (Modelo-Vista-Controlador) para desacoplar el almacenamiento de datos de la interfaz visual. Se definieron clases independientes utilizando los pilares de la Programación Orientada a Objetos (POO):
- **Encapsulamiento:** Atributos privados para proteger las credenciales y datos sensibles.
- **Herencia y Polimorfismo:** Especialización de roles a partir de una clase base `Usuario`.

## 4. Implementación
El desarrollo se realizó de forma modular en Python:
1. Construcción de los modelos base de datos en `app/models/`.
2. Diseño de interfaces visuales interactivas en la consola mediante la librería `rich`.
3. Conexión de flujos y persistencia de archivos en formato JSON a través de los controladores.
4. Integración de reportes gráficos con `matplotlib`.

## 5. Pruebas
Se crearon pruebas automatizadas utilizando el framework `pytest`. Se incluyeron escenarios para validar la creación correcta de incidentes, el control de cambios de estado y las validaciones de datos incorrectos (como contraseñas erróneas o campos vacíos), asegurando la estabilidad de la lógica de negocio.

## 6. Dificultades encontradas
La principal dificultad técnica radicó en sincronizar correctamente la lectura y escritura del archivo JSON al cambiar los estados de los objetos en tiempo real, lo cual se solucionó centralizando las operaciones de disco en métodos específicos del controlador de datos.

## 7. Mejoras futuras
- Implementar una base de datos relacional robusta (como SQLite o PostgreSQL).
- Desarrollar notificaciones automáticas por correo electrónico para alertar a los usuarios cuando sus tickets cambien de estado.
- Migrar la interfaz de consola a una aplicación web completa.