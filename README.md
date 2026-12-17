# MotoRápido: sistema de gestión de órdenes de servicio

## Integrantes y roles

| Integrante | Rol |
|---|---|
| Daniel García Meza | Product Owner y desarrollo |
| Deiner Infante | Scrum Master y desarrollo |
| Gabriel Bayona | Desarrollador principal |

## Enlaces

- **Video de sustentación (YouTube):** --
- **Tablero Kanban:** https://github.com/users/deinnerinfanteolarte-byte/projects/1/views/1?template_dialog_tab=featured&layout_template=board

## Cómo ejecutar el programa

1. Tener Python instalado.
2. Descargar o clonar este repositorio.
3. Abrir una terminal en la carpeta del proyecto.
4. Ejecutar:`python main.py`

## Visión del proyecto
 
> Para el taller MotoRápido, que pierde información por llevar las motos en un cuaderno, este sistema de consola permite registrar clientes, motos y órdenes de servicio, y consultar por placa el estado de cada moto, para responderles a los clientes y tener control del taller, incluso sin internet.
 
## Funcionalidades identificadas en la entrevista
 
1. Registrar cliente y moto.
2. Abrir órdenes de servicio.
3. Buscar el estado de una moto por placa.
4. Asignar un mecánico a cada orden.
5. Cambiar el estado de la moto.
6. Registrar repuestos y mano de obra, y calcular el total.
7. Ver el historial de una moto.
8. Ver reportes.
9. Controlar qué puede hacer cada usuario.

## Product Backlog priorizado

**HU** = Historia de Usuario.

### Resumen

| HU | Nombre | Épica | Prioridad | Puntos |
|---|---|---|---|---|
| HU1 | Registrar cliente y moto | Clientes y motos | Alta | 5 |
| HU2 | Abrir orden de servicio | Órdenes de servicio | Alta | 3 |
| HU3 | Buscar estado por placa | Órdenes de servicio | Alta | 2 |
| HU4 | Asignar mecánico | Órdenes de servicio | Media | 2 |
| HU5 | Cambiar estado | Órdenes de servicio | Media | 3 |
| HU6 | Agregar repuestos y mano de obra | Cobros | Media | 3 |
| HU7 | Calcular el total | Cobros | Media | 2 |
| HU8 | Ver historial de una moto | Historial y reportes | Media | 3 |
| HU11 | Permisos por usuario | Usuarios y permisos | Media | 5 |
| HU9 | Reporte diario | Historial y reportes | Baja | 3 |
| HU10 | Motos demoradas | Historial y reportes | Baja | 2 |
| HU12 | Ver celular cuando la moto esté lista (agregada en el refinamiento) | Órdenes de servicio | Alta | 2 |

La prioridad alta de HU1, HU2 y HU3 corresponde a lo que Don Hernán pidió primero: registrar al cliente con su moto, abrir la orden y saber su estado buscando por placa. La HU12 se agregó después, en el refinamiento.

### Épica 1: Clientes y motos

#### HU1. Registrar cliente y moto

**Como** Laura **quiero** registrar un cliente con su moto **para** no depender del cuaderno.

**Prioridad:** alta | **Estimación:** 5 puntos

**Criterios de aceptación:**

- Pide nombre, cédula y celular del cliente, y placa, marca, modelo y kilometraje de la moto.
- Solo acepta placas con tres letras, dos números y una letra, como ABC12D.
- No permite registrar dos veces la misma placa.
- Si hay un error, muestra un mensaje claro.
- Funciona sin internet.
- Conserva la información al cerrar el programa.

### Épica 2: Órdenes de servicio

#### HU2. Abrir orden de servicio

**Como** Laura **quiero** abrir una orden **para** dejar registrado qué le pasa a la moto.

**Prioridad:** alta | **Estimación:** 3 puntos

**Criterios de aceptación:**

- Pide la placa y el problema que presenta la moto.
- La orden queda en estado "recibida".
- Si la placa no está registrada, avisa con un mensaje claro.
- Conserva la orden al cerrar el programa.

#### HU3. Buscar estado por placa

**Como** Laura **quiero** buscar una moto por placa **para** decirle al cliente en qué estado va.

**Prioridad:** alta | **Estimación:** 2 puntos

**Criterios de aceptación:**

- Muestra el estado actual de la moto.
- Si la placa no existe, avisa con un mensaje claro.

#### HU4. Asignar mecánico

**Como** Don Hernán **quiero** asignar un mecánico a cada orden **para** saber quién tiene cada moto.

**Prioridad:** media | **Estimación:** 2 puntos

**Criterios de aceptación:**

- Permite elegir uno de los tres mecánicos del taller.

#### HU5. Cambiar estado

**Como** mecánico **quiero** cambiar el estado de mis motos **para** que se sepa cómo van.

**Prioridad:** media | **Estimación:** 3 puntos

**Criterios de aceptación:**

- Usa los estados recibida, diagnóstico, en reparación, lista y entregada.
- El mecánico solo puede cambiar las motos que tiene asignadas.

### Épica 3: Cobros

#### HU6. Agregar repuestos y mano de obra

**Como** Don Hernán **quiero** agregar repuestos y mano de obra a una orden **para** saber qué cobrar.

**Prioridad:** media | **Estimación:** 3 puntos

**Criterios de aceptación:**

- Pide el repuesto, la cantidad y el precio.
- Pide el valor de la mano de obra.

#### HU7. Calcular el total

**Como** Don Hernán **quiero** que el sistema saque el total **para** saber cuánto cobrar.

**Prioridad:** media | **Estimación:** 2 puntos

**Criterios de aceptación:**

- Suma los repuestos (cantidad × precio) y la mano de obra.

### Épica 4: Historial y reportes

#### HU8. Ver historial de una moto

**Como** Don Hernán **quiero** ver el historial de una placa **para** saber qué se le ha hecho a la moto.

**Prioridad:** media | **Estimación:** 3 puntos

**Criterios de aceptación:**

- Muestra todas las visitas de la moto y qué se le hizo en cada una.

#### HU9. Reporte diario

**Como** Don Hernán **quiero** un reporte diario **para** saber cómo cerró el día.

**Prioridad:** baja | **Estimación:** 3 puntos

**Criterios de aceptación:**

- Guarda la fecha en que la moto entra y la fecha en que se entrega.
- Muestra cuántas motos entraron, cuántas se entregaron y cuánto se facturó.

#### HU10. Motos demoradas

**Como** Don Hernán **quiero** ver las motos demoradas **para** saber cuáles no están listas.

**Prioridad:** baja | **Estimación:** 2 puntos

**Criterios de aceptación:**

- Lista las motos que llevan más de tres días en el taller sin estar listas.

### Épica 5: Usuarios y permisos

#### HU11. Permisos por usuario

**Como** Don Hernán **quiero** que cada persona haga solo lo que le corresponde **para** que la plata y los reportes solo los vea yo.

**Prioridad:** media | **Estimación:** 5 puntos

**Criterios de aceptación:**

- Laura registra clientes, motos y órdenes.
- Los mecánicos solo cambian el estado de sus motos asignadas.
- Solo Don Hernán ve la plata y los reportes.

## Gestión del Sprint 1 (Scrum Master - Deinner Infante)

### Objetivo del Sprint 1 (Sprint Goal)
Desarrollar y validar la primera versión funcional del sistema de consola MotoRápido, permitiendo el registro único de clientes y motocicletas, la apertura de órdenes de servicio, la consulta rápida por placa y la persistencia local de información en formato JSON.

### Seguimiento en Tablero Kanban
El flujo de trabajo se organizó en tres columnas (**Por hacer**, **En progreso**, **Hecho**) para garantizar visibilidad del avance diario del equipo:

- **Inicio del Sprint:** ![Kanban Inicio](evidencias/kanban_inicio.png)
- **Mitad del Sprint:** ![Kanban Mitad](evidencias/kanban_mitad.png)
- **Cierre del Sprint:** ![Kanban Final](evidencias/kanban_final.png)

### Daily Standups

#### Daily 1 — 15/12/2026
- **Daniel (Product Owner):** Definió la visión del producto, las 9 funcionalidades clave de la entrevista y el alcance del Sprint 1. Próximo paso: revisar historias de usuario. Impedimentos: ninguno.
- **Gabriel (Desarrollador):** Creó la estructura inicial del proyecto (`main.py`, `datos.json`) y la validación del formato de placa. Próximo paso: programar el registro de cliente y moto. Impedimentos: ninguno.
- **Deinner (Scrum Master):** Configuró el tablero Kanban y definió los casos de prueba funcionales. Próximo paso: verificar la primera entrega de código. Impedimentos: ninguno.

#### Daily 2 — 16/12/2026 (Mañana)
- **Daniel (Product Owner):** Validó los mensajes de consola y criterios de aceptación de cada opción del menú. Próximo paso: preparar notas para la sustentación. Impedimentos: ninguno.
- **Gabriel (Desarrollador):** Implementó el registro de clientes/motos, la apertura de órdenes y la búsqueda por placa. Próximo paso: asegurar la persistencia al cerrar en `datos.json`. Impedimentos: ninguno.
- **Deinner (Scrum Master):** Ejecutó pruebas iniciales y coordinó la sincronización de ramas en GitHub. Próximo paso: capturar las 7 pruebas funcionales en terminal. Impedimentos: ninguno.

#### Daily 3 — 16/12/2026 (Tarde)
- **Daniel (Product Owner):** Revisó el cumplimiento total del Sprint Goal frente al backlog inicial. Próximo paso: grabar su parte del video de sustentación. Impedimentos: ninguno.
- **Gabriel (Desarrollador):** Finalizó el guardado automático en `datos.json` y dejó el código limpio para demostración. Próximo paso: grabar demostración en vivo del sistema. Impedimentos: ninguno.
- **Deinner (Scrum Master):** Completó las 7 pruebas funcionales, subió las evidencias al repositorio y consolidó la documentación en el `README.md`. Próximo paso: fusionar ramas a `main` y coordinar el video grupal. Impedimentos: ninguno.
![Evidencia Daily Standups Sprint 1](evidencias/dailys_sprint1.png)

### Pruebas Funcionales Ejecutadas (QA)

| # | Caso de prueba | Entrada utilizada | Resultado esperado | Estado | Evidencia |
|---|---|---|---|---|---|
| 1 | Registro exitoso de cliente y moto | Placa `ABC12D`, cédula `1098765432`, Carlos Pérez, Yamaha FZ 2.0 | Registro guardado y mensaje de confirmación | Aprobada | ![Prueba 1](evidencias/prueba_1_registro_ok.png) |
| 2 | Validación de placa duplicada | Placa `ABC12D` (ya registrada) | El sistema bloquea el duplicado y muestra advertencia | Aprobada | ![Prueba 2](evidencias/prueba_2_placa_duplicada.png) |
| 3 | Validación de formato de placa inválido | Placa `12345` | Rechazo de placa y solicitud de formato `ABC12D` | Aprobada | ![Prueba 3](evidencias/prueba_3_placa_invalida.png) |
| 4 | Apertura de orden de servicio | Placa `ABC12D`, problema: cambio de aceite y frenos | Creación de Orden #1 con estado `recibida` | Aprobada | ![Prueba 4](evidencias/prueba_4_abrir_orden.png) |
| 5 | Consulta exitosa de estado por placa | Placa `ABC12D` | Muestra datos de la moto, orden #1 y estado actual | Aprobada | ![Prueba 5](evidencias/prueba_5_consultar_ok.png) |
| 6 | Consulta de placa inexistente | Placa `ZZZ99Z` | Informa que no se encontró motocicleta con esa placa | Aprobada | ![Prueba 6](evidencias/prueba_6_placa_inexistente.png) |
| 7 | Persistencia de datos en JSON | Opción `0` (Guardar y salir) y reinicio de `main.py` | Al volver a abrir y consultar `ABC12D`, los datos persisten | Aprobada | ![Prueba 7](evidencias/prueba_7_persistencia.jpg) |

---

### Sprint Review

| HU | ¿Aceptada? | Motivo |
|---|---|---|
| HU1 | Aceptada | Registra cliente y moto, rechaza placas repetidas o mal escritas y conserva los datos al cerrar. |
| HU2 | Aceptada | Abre la orden en estado "recibida", avisa si la placa no está registrada y conserva la orden al cerrar. |
| HU3 | Aceptada | Muestra el estado de la moto y avisa si la placa no existe. |

---

### Retrospectiva del Sprint 1
- **¿Qué funcionó bien?** La comunicación constante en el equipo, la división clara de responsabilidades entre Product Owner, Desarrollo y Scrum Master, y el uso de ramas en GitHub para evitar pérdida de código.
- **¿Qué se puede mejorar?** Realizar las pruebas funcionales de manera más temprana durante el desarrollo para detectar detalles de formato antes del cierre del sprint.
- **Compromiso de mejora para el Sprint 2:** Implementar las funcionalidades pendientes del backlog (asignación de mecánicos, cálculo de repuestos/mano de obra y control de roles) aplicando pruebas continuas por cada módulo terminado.

## Refinamiento del Product Backlog

**Solicitud de cambio de Don Hernán:** cuando una moto quede lista, quiere ver en pantalla el celular del cliente para llamarlo de una vez.

**Decisión:** se agregó como HU12 en la épica Órdenes de servicio y se atenderá en el Sprint 2.

#### HU12. Ver celular cuando la moto esté lista

**Como** Don Hernán **quiero** ver el celular del cliente cuando su moto quede lista **para** llamarlo de una vez.

**Prioridad:** alta | **Estimación:** 2 puntos

**Criterios de aceptación:**

- Al cambiar la moto a estado "lista", muestra el celular del cliente.

**Cambio de prioridades:** HU4 y HU5 pasan de media a alta, porque para mostrar el celular primero se debe poder cambiar el estado de la moto, y cada mecánico solo cambia las que tiene asignadas.

## Sprint 2

**Objetivo:** que cada moto tenga un mecánico asignado, que se pueda actualizar su estado y que se vea el celular del cliente cuando esté lista.

| HU | Historia | Prioridad | Puntos |
|---|---|---|---|
| HU4 | Asignar mecánico | Alta | 2 |
| HU5 | Cambiar estado | Alta | 3 |
| HU12 | Ver celular cuando la moto esté lista | Alta | 2 |

**Total:** 7 puntos.


### 1. Tablero Kanban
- **Inicio del Sprint:**
  ![Kanban Inicio](evidencias/kanban_inicio.png)
- **Mitad del Sprint:**
  ![Kanban Mitad](evidencias/kanban_mitad.png)
- **Cierre del Sprint:**
  ![Kanban Final](evidencias/kanban_final.png)
