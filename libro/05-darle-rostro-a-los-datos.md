# Capítulo 5. Darle rostro a los datos

![Una cuadrícula de puntos forma la silueta de una persona](img/cap05.png)

Daniela volvió con una libreta llena. Dos días después, en la reunión de diseño, alguien preguntó si el buscador debía permitir filtros avanzados. Hubo opiniones a favor y en contra. Entonces ella preguntó: «¿Rosa los usaría con una sola mano?». La discusión terminó en un minuto.

Ese es el servicio que prestan las herramientas de este capítulo: llevan a la reunión a quien no puede estar.

## Personas

Una *persona*, en este oficio, es un personaje construido a partir de la investigación. Resume a un grupo que se comporta de manera parecida y permite razonar con un caso concreto en lugar de con «el usuario». La guía de prototipado de UXPin la compara con tener a alguien más en la sala cuando se toman decisiones.

Una buena persona contiene lo que ayuda a decidir, y poco más:

| Elemento | Rosa, vendedora de ruta |
| --- | --- |
| Qué intenta | Cerrar entre ocho y doce visitas antes de las cuatro |
| En qué condiciones | De pie, una mano libre, señal intermitente, clientes apurados |
| Qué sabe | Conoce de memoria a sus clientes y los apodos de cada producto |
| Qué le preocupa | Que llegue algo equivocado y perder la confianza del cliente |
| Qué usa hoy | WhatsApp y una libreta para «lo de siempre» |
| Qué la haría cambiar | Terminar antes de lo que tarda en escribirlo |

Observa lo que falta: edad, estado civil, pasatiempos, foto de archivo. Hay guías que aconsejan llenar la ficha de detalles biográficos para que el personaje cobre vida. Los detalles son útiles cuando explican una conducta. Cuando solo decoran, invitan a diseñar con estereotipos.

La otra tentación es inventarlas en una sala de reuniones. Una persona imaginada por el equipo dirá siempre lo que el equipo ya pensaba. Si todavía no has investigado y necesitas empezar, escríbela, llámala *supuesta* y anota qué tendrías que averiguar para confiar en ella.

Tres suelen bastar. Con ocho, nadie las recuerda.

## Historias de usuario e historias de trabajo

La historia de usuario es bien conocida en los equipos ágiles:

> Como \[rol\], quiero \[acción\], para \[beneficio\].

Funciona cuando el rol y el beneficio aportan algo. En muchos proyectos se degrada hasta quedar en un trámite: «Como usuario, quiero un botón de guardar, para guardar».

La historia de trabajo, difundida por la empresa Intercom, cambia el punto de partida. En lugar del rol pone la situación:

> Cuando \[situación\], quiero \[motivación\], para \[resultado\].

Compara:

> Como vendedora, quiero buscar productos, para agregarlos al pedido.
>
> Cuando el cliente me dicta «la pega azul» y no hay señal, quiero encontrarla con la palabra que él usó, para no hacerlo esperar ni equivocarme.

La primera se cumple con el buscador por código que ya había fracasado. La segunda lo descarta. Trae dentro sus condiciones de prueba: apodo, sin conexión, rápido, sin error.

No hace falta casarse con un formato. Hace falta que la situación esté escrita en alguna parte.

## Escenarios

Un escenario es una historia corta con principio, dificultad y final. Sirve para diseñar flujos completos y, más adelante, para dar contexto en las pruebas.

> Son las once y veinte. Rosa llega a la cuarta ferretería del día. Don Julio está cortando tubo para un cliente. Sin dejar de trabajar, le pide lo de siempre, le quita la pega azul y agrega dos cajas de codos de media pulgada. Rosa está junto a la percha del fondo, donde no hay señal. Tiene que confirmarle el total antes de que entre otro cliente.

Un párrafo así contiene más requisitos útiles que muchas matrices. También deja ver los que nadie había pedido: calcular el total sin conexión.

## El mapa de experiencia

La persona responde *quién* y la historia responde *en qué situación*. El mapa de experiencia muestra el recorrido entero, incluidos los tramos en los que tu producto no aparece.

![El ánimo de Rosa cae cuando busca los productos](img/mapa-experiencia.png)

*Mapa de experiencia de un pedido en ruta: etapas, ánimo, hechos y oportunidades (caso ficticio)*

De izquierda a derecha avanza el tiempo; la curva resume cómo se siente Rosa en cada etapa, según lo observado. El punto más bajo está en la búsqueda, y ahí conviene poner el primer esfuerzo de diseño. La última etapa también enseña algo: cuando un pedido falla, Rosa llama a la bodega, una actividad que ningún documento del proyecto mencionaba.

Para construir un mapa que sirva, la guía de prototipado de UXPin, apoyada en el trabajo de Adaptive Path, sugiere tres movimientos: reunir evidencia de varias fuentes, trazar el recorrido desde el punto de vista de una persona concreta y contar una historia con jerarquía, donde lo importante se vea primero. Dos advertencias:

- **Mapea lo que ocurre hoy** antes de dibujar lo que quisieras que ocurriera. Mezclar ambos en una hoja confunde a todos.
- **No inventes la curva.** Si no sabes cómo se siente alguien en una etapa, deja un signo de interrogación. Es una pregunta para la próxima visita.

## Que no terminen en un cajón

Estos materiales mueren con facilidad. Se presentan, se aplauden y se archivan. Sobreviven cuando se usan para decidir. Algunas costumbres ayudan:

- Empezar cada revisión de diseño leyendo un escenario en voz alta.
- Escribir en cada tarea a qué situación responde.
- Actualizar la ficha cuando la realidad la contradiga, y contar en la siguiente reunión qué cambió.
- Imprimir el mapa y pegarlo donde el equipo toma café.

### Para llevar a la práctica

1. Escribe la ficha de una persona con las seis filas de la tabla. Marca con un asterisco cada dato que supones. Esos asteriscos son tu plan de investigación.
2. Toma cinco historias de usuario de tu proyecto y reescríbelas con «Cuando…». Descarta las que no logres situar.
3. Dibuja el recorrido completo de una tarea, con lo que pasa antes y después de abrir tu sistema. Busca el punto más bajo y compáralo con aquello en lo que el equipo está trabajando esta semana.

## Laboratorio 3. De las notas a los problemas

**ChatGPT · 40 minutos · Archivo:** `notas_visitas.md`, con las notas anónimas de cinco visitas

1. Agrupa las notas a mano. Escribe una frase por grupo.
2. Adjunta el archivo y envía:

> Agrupa estas notas por problema. Para cada grupo escribe una frase, cita el número de las notas que la apoyan e indica cuántas personas distintas lo mencionan. Separa los hechos de tus interpretaciones. En una lista aparte pon lo que aparece una sola vez, lo que contradice al resto y lo que es una petición de función. No propongas soluciones ni calcules porcentajes.

3. Comprueba **todas** las citas contra el archivo.
4. Busca tres notas y mira qué hizo con ellas: la 3.3, la 4.1 y la 5.1.
5. Escribe con el resultado una historia de trabajo que empiece por «Cuando…».

**Lo lograste si** encontraste al vendedor cuyos clientes sí dictan por código. Un buen resumen lo borra con facilidad, y obliga a conservar esa forma de buscar.

---

[← Capítulo 4. Salir a conversar](04-salir-a-conversar.md) · [Índice](../README.md) · [Capítulo 6. Ordenar la casa →](06-ordenar-la-casa.md)
