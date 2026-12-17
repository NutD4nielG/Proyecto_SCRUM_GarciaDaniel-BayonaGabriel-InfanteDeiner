# MotoRápido: sistema de gestión de órdenes de servicio

## Integrantes y roles

| Integrante | Rol |
|---|---|
| Daniel García Meza | Product Owner y desarrollo |
| Deiner Infante | Scrum Master y desarrollo |
| Gabriel Bayona | Desarrollador principal |

## Enlaces

- **Video de sustentación (YouTube):** https://drive.google.com/file/d/1cdpCOqiGonsr5Kq6ecCXOYElpC_g37SL/view?usp=drive_link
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

(00:00)Hola a todos, soy Daniel Enfante, el Eclipse Master del Project 2.
(00:04)Junto a negracia mesa, no se puede torover y gabe el bayonado.
(00:09)Desarrollador principal, creamos moto propio.
(00:12)Un sistema de conson en Python diseñado para que el taller deja atrás el cuaderno y pueda
(00:16)registrar clientes, motos y ordenes de servicio.
(00:19)Incluso, sin un tipo de internet, datos de labores o nada.
(00:25)Hola, soy Daniel Enfante y fui el productor de este caso para el proyecto de
(00:31)Scrum, el rol fue representado una verdad pues dentro de este equipo de trabajo, yo organizé
(00:35)lo que pedió, entonces definí lo que iba primero y decidí si cada historia pues básicamente
(00:40)estaba cumpliendo.
(00:41)Ahora para la visión, no entiendo un taller de motos y yo a todo en un cuardo y lo que
(00:46)sucede cuando rodean en esclas ojas de moja, pues se pierden o nos entienden en la letra
(00:51)y pasa que también los clientes llaman tuve la pregunta si es un moto y está listo.
(00:55)Entonces nuestra visión en su sistema de consola que permite registrar los clientes, las
(01:00)motos y también las órdenes que ingresan la necesidad del moto taller y pues también
(01:04)puede consultar por placa el estado de cada moto, incluso si no cuenta con internet porque
(01:09)no os contó que a veces se le va.
(01:11)Entonces de la entrevista sacamos nueve funcionales diferentes, que son registrar clientes
(01:15)y moto, abrir órdenes, buscar por placa, asignar mecánico, cambiar el estado, cobrar
(01:21)repuestos y manuar ahora, ver el historial, ver reportes y controlar qué pueda ser cada
(01:26)usuario.
(01:27)Entonces todas esas funcionales salen de la misma entrevista, entonces que se incluyan
(01:32)dentro del proyecto.
(01:35)Ahora para el product backlog, pues con esas funcionales se armó esta misma lista donde
(01:41)se destacaron cinco epica diferentes, que son las temas grandes y las son las historias
(01:45)iniciales que en las pérdidas definimos como historias de usuarios, nueve también
(01:48)les asignamos su puntaje y también su prioridad.
(01:53)Entonces la historia de usuario uno como Laura quiere registrar un cliente con su moto para
(01:57)nueve prender de acuerdo, se acepta si pide lo de todo el cliente y de la moto, solo recibe
(02:03)las placas como a veces uno, dos y una letra, en este caso pues la por ejemplo no puede
(02:08)ser de ejemplo la de y no permite ingresar placa repetidas y tiene que mostrar tanto
(02:14)mensajes claros como también si hay un funcionamiento tanto con internet y pues también debe
(02:20)conservar la información al cerrar para la historia de usuario tres como Laura quiero
(02:29)buscar una moto por placa para decir la cliente en que estado actual se encuentra, pues
(02:34)es la reloj de la moto, entonces se acepta si solo muestra el estado y pues ya veis que
(02:40)la placa no existe.
(02:43)Entonces la historia de usuario uno y la dos y tres siempre unidad alta porque me dan
(02:49)por las pideo primero para poder dejar el cual que ya pueden empezar a aplicar el programa
(02:54)y el mismo no digo que los respuestos y también el historial y los reportes pues podían esperar
(03:00)para estimar, comparar la dificultad y entonces la historia de usuario tiene cinco puntos
(03:07)porque ya más datos y validaciones y por otro lado la historia de usuario tres tiene
(03:12)dos porque soles de consulta, por lo tanto pues no requieren más de validaciones sin
(03:16)un mal de revisar los datos que ya quedan guardados, en cuanto al Spring Review, entonces
(03:22)la historia de usuario uno registro pues la moto rechas a la placa mal escrita y no dejo
(03:27)repetirla por lo tanto en la historia de usuario uno se acepta y por parte la historia
(03:32)de usuario dos la orden quedó en recibida y si la placa no está registra avisa, entonces
(03:38)también esta historia de usuario se acepta, por parte de la historia de usuario tres
(03:43)monstruo el estado y también hizo cuando la placa no existe, entonces eso también cumple
(03:48)con las conteres de aceptación, por lo tanto pues esta historia de usuario tres se
(03:52)acepta en cuanto al refinamiento y al Spring dos pues entonces sucede que ya después de
(04:00)finalizado al Spring do or Hernán nos hace, nos pide algo nuevo y que refiere que es
(04:07)cuando una moto ya se encuentra en su estado de poder ya que puede ser recibida por parte
(04:14)del cliente que llega a una edificación de celular del cliente para llamarlo una vez
(04:21)y pues que esto ya obtenga la notificación básicamente, entonces esto es lo que se
(04:28)utiliza en los refinamientos agregaron en la historia de usuario 12 en donde se agrega
(04:34)con una prioridad alta y se agrega al final de la lista pero no…
(04:38)porque no tengo una prioridad alta, sino como fue una petición que se realizó después del
(04:43)esprinuno, por eso quedó el final de la lista. Y como todas las motos, pues como ya mencionaba,
(04:50)quedan el lista, pero entonces primero hay que poder cambiar el estado, que es la historia de
(04:55)user número cinco, y así saber que mecánico la tiene, que es la historia de usuario cuatro,
(04:59)por eso las tu subieron de prioridad, que eran la prioridad media, pasaron a prioridad alta.
(05:04)Y entonces el esprindos queda de manera que con el usuario cuatro, las cinco y la doce,
(05:10)que han apuntando a siete puntos, y está planificado. Bueno, vamos a empezar con el tablero de
(05:18)Canban, que lo creen. Bueno, como primer inicio, acá están las tareas que nos toca hacer,
(05:27)que el acero uno le toca a la definición y edición y funcionalidad, es que esa palabra le toca a
(05:32)Daniel en la en el cero dos, estructura de base y validación de placa, esa parte le toca a
(05:38)Gabriel, registro y cliente y motos indúplica de ese tome le toca a Gabriel, en el cero cuatro,
(05:45)peertura de orden y consulta por placa a Gabriel, en la presidencia de este cable y por último,
(05:51)la parte mía que se disputa las siete pruebas y documentación del esprinuno. Como segunda imagen,
(05:57)aquí mostramos como prueba que ya hiamos por la segunda parte, la segunda parte de la
(06:04)tabla de Canban, que ya llevamos la mitad ya hecha, y por último el cierre del esprin uno,
(06:11)y aquí ya estaba, ya todo he hecho las siete, antiguas seis columnas, de base de las tareas que
(06:20)teníamos que hacer cada uno, ya están hechas. En la segunda parte mostrándolemos acompañado en la
(06:29)tabla de Canban y la del uno, que esa le empezamos a hacer el 15 hasta el 16, no ningún problema,
(06:38)todo estuvo bien, al niel le tocó lo de proyecto over, definición de la visión del producto a las
(06:44)nueve funciones alias, clave de la entrevista y al alcance de el esprin uno. Gabriel,
(06:50)desarrollador, creó la estructura del proyecto Mai y Data Jason y la variación de formato de
(06:55)placa. Aproximo paso programa del registro y cliente y moto. Dainer es un master, configultable
(07:03)pero el Camai definió las casas de prueba funcionales, próximo paso, verificar la primera entrega del código, independiente.
(07:11)Dimentos ninguno. En el Daid 2, Daniel Bruto, Valleol, mensaje de console y criterio de aceptación de
(07:21)cada acción del menú, aproximo paso, preparar notas para la sustentación, implemento ninguno. Gabriel,
(07:26)desarrollador, implementó el registro del cliente, motos, la apertura del orden, la busca por placa,
(07:33)aproximo paso, asegurar la presistencia al cenar en Data Jason y impedimento ninguno. De
(07:40)otra vez yo, es un master ejecuto a la preveniciales y coordino la sincronización de ramas de
(07:45)Heat Hub aproximo paso. Catrolas 7 prueba funcionales y terminar impedimentos ninguno
(07:50)tuvimos. En el Daid 3, Daniel, productor, reviso el cumplimiento, totatele, Spring Glow,
(07:55)Frontel, Back, Blown. Inicial, aproximo paso, grabar su parte del video, de sustentación, tampoco
(08:03)ningún problema. Gabriel, desarrollador, fiasso el guardado automático de Data Jason y
(08:09)dejó el código limpio para demostrar próximo paso, grabar la demostración en vivo del sistema
(08:15)y independimentos ninguno hubo. Y por último, el escroveno master que soy yo. Computó la 7
(08:22)prueba funcionales, subió la identidad del repuditorio y consolidó la documentación
(08:26)en el Redmi, Md. Ratsimo paso, funcionaran más en MAD y coordinaron el videogrupal. Un
(08:31)ni ninguno. Aquí ya pueden ver otra vez los prevas.
(08:37)con el grupo de mis compañeras, las mejores.
(08:42)Muy buenas a todos, Yucic Gabriel, el desarrollo principal de este proyecto.
(08:47)Y el programa está hecho en Python, sí, pues a por ahí, y funciona de forma local,
(08:51)usando el archivo de datos, jotesón, donde guardan más tres listas,
(08:54)clientes, montos y cletas y órdenes.
(08:59)Esto garantiza que no se pierda la información al ser el programa y que funciona que es
(09:02)interna.
(09:04)En el punto de bella implementaba validaciones como el formato exacto de la placa,
(09:07)triletra de números y una letra como a veces, 1, 2, 3, el control de las placas duplicadas,
(09:14)campos obligatorios y que no me traje como un brantero no negativo.
(09:16)Entonces, siempre vamos a hacer una pequeña construcción de cómo funciona el programa.
(09:21)Seccionamos la opción 1, requiere ser cliente, marizzo A, B, C, 12, C, C, 1,
(09:41)donde aquí están, podemos ver los camillos, parcarotón, llamáfa.
(09:53)Es muy bueno, bueno, la moto es F7, es muy tosero, que me traba un proyecto que me traje
(10:01)donde el que me trajo, todo lo que hay en el sitio.
(10:06)Listo, a más arriba una orden, la placa que ya teníamos a B, C, 12, D, el problema
(10:16)de falla en el cd3.
(10:19)Listo, antes de ya de estar guardado, la orden, monta y acá en un extra, que la verdad
(10:39)diría 50 más de esa guardada, un diseño a placa, la moto, con el modelo, el número
(10:45)de orden, problema que reporta y el exacto al norte, más de guardar y salir.
(10:51)Y vamos a volver a correr el programa, la 3, A, B, C, 12, D, sigue guardado, no se pierden
(11:01)los archivos.
(11:03)Y ahora aquí pasa, si yo es el dicciono del opción 1, y no compro con los parámetros
(11:07)de las 3 letras de número es una letra, porque te va a poner A, B, C, D, 1, C, 2, más
(11:17)decir que en el simbario que usa 3 letras de números, y me tiran hasta el ejemplo.
(11:23)Listo, esa es la amestación de cómo funciona el programa.
(11:27)Otros subimos el programa, aquí, en una rama parte para la nueva solicitud de un código
(11:32)original.
(11:33)Y la verdad, desde mi experiencia como desarrollador, considero que durante este Spring,
(11:39)logramos un buen resultado, porque conseguimos implementar las tres funcionalidades principales
(11:42)de sistema, registrar clientes y motocicletas, abrir órdenes de servicio y consultar el
(11:46)estado por placa.
(11:47)Queremos continuar a siguiente, yo pieno que mantener la comunicación entre los integrantes,
(11:52)trabajar de manera organizada y guardar las evidencias de los avances, que están, pienso
(11:56)que vamos a empezar a realizar más pruebas antes de entregar los códigos y realizar que
(12:02)todas las funcionalidades traen correctamente juntes, que vamos a dejar de hacer, tenemos
(12:08)que evitar hacer cambios y comprobar primero que afecten a otra parte del programa.
(12:13)Y la verdad, como predizad, me voy a ir mismas y meter de Python poniéndolo en práctica
(12:16)el manejo de archivo jota son y el uso de quiza, mediante las ramas y comidas.
(12:21)Para el siguiente Spring, espero que podamos organizarlo mejor y desarrollar las nuevas
(12:24)funcionalidades con menos inconvenientes.
(12:28)Muchas gracias.
(12:29)Bueno, en mi trabajo, cómo me hace, a mi me tocó ser las pruebas.
(12:33)Bueno, en la primera prueba.
(12:37)en el registro, pero uno, el exitoso del cliente inmoto ingresada a Carlos Pérez con Sedulad
(12:47)y la moto ya baja a una freseta 2.0, con placa ABC12D, el sistema guardo el registro
(12:56)y el mensaje de confirmación, en la segunda prueba hicimos la habilidad de placa duplicadas
(13:06)intentamos registrar nuevamente la placa ABC12D y el sistema bloqueo mostrando una albertencia
(13:14)clara, no se puede registrar ya existe una moto secreta con esa placa, en la prueba 3 hicimos
(13:23)la habilidad de forma de placa en válido, probamos una placa que no se pudiera, que es
(13:30)1, 2, 3, 4, 5, y nos apareció en la invalización y como es decir debe estar una placa}
(13:38)y no dio un ejemplo también, para la cuarta parte, en la apertura de orden de servicio, con
(13:48)la placa ABC12D, reportamos cambo de aceite y revisión y frenos, y el sistema creó
(13:54)a orden 1, al momento de esta recibido el servicio, bueno la moto, por decir así, bueno
(14:15)en el quinto, consultar al buscar la ABC12D, muestra la auto de la moto, el número de orden
(14:25)y el problema, y como está el estado de la moto, que le puede faltar y todas esas cosas,
(14:31)en la prueba 6 consulta de la placa en insistencia, al buscar una placa que, si existe, esa placa
(14:38)no aparece y nos dice que nos encontró una moto secreta con esa placa, en la prueba 7 hicimos
(14:46)una vez la presidencia de datos en Jason, salimos con la 8.0, guardad y salir y volvimos
(14:52)a cortar Mai, consultamos la ABC12D y los datos siguen guardados como sin nada, bueno,
(15:03)la Serraina, la restrativa del Spring 1, lo mejor que nos funcionó, fue la comunicación
(15:11)constante, la edición de Clara en los roles y el uso de ramas en GitHub para no perder
(15:17)el código, como punto de mejorar eintificamos que vemos hacer las pruebas funcionales más
(15:22)de el plano durante el desarrollo para detetar detalles formes, matos antes del cierre, por
(15:28)eso nuestro compromiso para el Spring 2 es aplicar pruebas continuas, por cada móvil
(15:33)terminado empezando por la asignación de mecánicos, el cambio de estado y la nueva historia
(15:40)y un 12 para ver el celular del cliente, cuando son motos de lista, muchas gracias, por
(15:47)todo su atención, aquí le vamos a achar la última repasaitipe que vean y gracias por ver
(15:53)este video.