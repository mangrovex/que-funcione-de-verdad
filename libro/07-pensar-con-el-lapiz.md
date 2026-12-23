# Capítulo 7. Pensar con el lápiz

![Un lápiz dibuja una pantalla con línea punteada](img/cap07.png)

Hasta ahora casi no hemos hablado de pantallas. Ya era hora, y vamos a empezar por las feas.

Un boceto es una pregunta dibujada. Cuesta tan poco que puedes hacer diez y botar nueve sin dolor. Un diseño terminado, en cambio, llega cargado de horas, y las horas se defienden solas.

## Bocetos: cantidad antes que calidad

Las guías de UXPin y Treder coinciden en las virtudes del papel: no trae plantillas ni reglas, invita a participar a quien no diseña y no da pena tirarlo. Su defecto también es conocido. No guarda versiones, no se reutiliza y es difícil de compartir a distancia.

Un ejercicio que funciona con equipos mixtos toma menos de una hora:

1. Lean juntos el escenario en voz alta.
2. Cada persona dobla una hoja en ocho y dibuja ocho soluciones en ocho minutos. Una por minuto, sin detalles.
3. Cada quien escoge la mejor de las suyas y la explica en un minuto.
4. El grupo marca las *partes* que le interesan, no los dibujos completos.
5. Una persona recoge las partes y dibuja una versión combinada.

Los ocho minutos son breves a propósito. Las tres primeras ideas suelen ser las que todos traían de casa. Lo interesante aparece hacia la quinta, cuando se acaban las obvias.

Si alguien dice que no sabe dibujar, muéstrale que todo se resuelve con rectángulos, líneas y palabras. En el taller de El Estero, el mejor boceto lo hizo Carla: una lista larga con las filas dudosas arriba y las normales plegadas abajo. Nadie del equipo de sistemas había pensado en separar lo dudoso de lo normal.

## Qué es un wireframe

El wireframe es el plano de una pantalla. Muestra qué hay, en qué orden y con qué importancia, y deja para más tarde el aspecto. Según las guías de UXPin, debe comunicar cinco cosas: estructura, contenido, jerarquía de la información, funcionalidad y comportamiento.

Treder usa una comparación con mapas: el plano de una ciudad te permite entender sus calles y no te deja apreciar su belleza. De eso se trata.

![Un wireframe muestra orden y prioridad, sin decidir el aspecto](img/wireframe.png)

*Wireframe anotado de la pantalla de pedido de El Estero (caso ficticio)*

El dibujo muestra la pantalla de Rosa ya corregida, después de varias rondas de bocetos y de las pruebas del capítulo 10. Las cinco notas explican lo que una imagen quieta no puede contar. Sin ellas, quien programa tendría que adivinar qué pasa cuando no hay señal, y adivinar es la forma más cara de documentar.

## Cuánto detalle

El nivel de detalle se llama *fidelidad*, y se puede subir en unas dimensiones sin tocar otras. Un wireframe puede tener textos reales y ningún color, o mostrar cada interacción con cajas grises.

La pregunta práctica es: ¿qué decisión tiene que permitir este dibujo?

| Necesito decidir | Basta con |
| --- | --- |
| Qué bloques hay y en qué orden | Cajas con un título |
| Si el contenido cabe y se entiende | Textos y datos reales |
| Cómo se avanza entre pantallas | Varias pantallas unidas con flechas |
| Qué construir exactamente | Wireframe anotado, con estados y errores |

Cada marca comunica. Si usas cinco tonos de gris sin querer decir nada con ellos, alguien preguntará qué significan. La guía de wireframing recomienda limitar las variaciones: dos o tres tonos, dos o tres tamaños de letra. La monotonía es una ventaja aquí, porque deja ver lo importante.

## Contenido real desde el principio

Hay una costumbre que arruina más diseños que la falta de talento: rellenar con texto falso. El *lorem ipsum* siempre cabe. Siempre mide lo mismo. Nunca contiene «Adhesivo para PVC presión alta, secado rápido, tarro de 1/32 de galón».

Pide datos de verdad desde el primer wireframe y busca los extremos:

- el nombre más largo y el más corto;
- la lista vacía, la de una sola fila y la de trescientas;
- el precio con seis cifras;
- el cliente nuevo, sin historial, para quien «lo de siempre» no existe.

Este último caso dejaba en blanco la mejor pantalla de la aplicación. Se descubrió con lápiz, un martes, a costo cero.

## Los estados que se olvidan

Cada pantalla es en realidad varias. Antes de dar por terminado un wireframe, revisa estas seis:

1. **Vacía:** todavía no hay nada. ¿Qué invita a hacer?
2. **Cargando:** ¿la persona sabe que debe esperar?
3. **Parcial:** hay pocos datos. ¿Se ve rota?
4. **Con error:** ¿explica cómo salir?
5. **Sin permiso o sin conexión:** ¿qué se puede hacer de todos modos?
6. **Ideal:** la única que suele aparecer en las presentaciones.

## ¿Papel o herramienta?

Las guías comparan con paciencia pizarras, recortes, plantillas, procesadores de texto, programas de presentaciones, editores gráficos y aplicaciones especializadas. La conclusión, sin la publicidad, cabe en pocas líneas:

- Para explorar, papel o pizarra. Ganan en velocidad y participación.
- Para acordar con gente que está lejos, reutilizar piezas o mantener versiones, una herramienta digital.
- Para salir del paso, un programa de presentaciones que todos sepan usar.
- Para casi nada, un procesador de texto.

La herramienta importa menos que la conversación. Si el boceto de la pizarra ya lo entiende todo el equipo, tómale una foto, compártela y sigue adelante. Redibujarlo solo para que se vea profesional es trabajo que nadie va a agradecer.

## Dibujar cosas que se puedan construir

Un principio de la guía de wireframing merece estar pegado en la pared: tus diseños se van a construir. Dibujar un mapa interactivo toma quince segundos. Hacerlo funcionar sin conexión, con el catálogo completo y en un teléfono de gama baja, puede tomar un mes.

Invita a quien programa a ver los bocetos, no solo los wireframes finales. Hará dos preguntas valiosas: cuánto cuesta esto y qué versión más simple resuelve lo mismo. En El Estero, el desarrollador propuso guardar en el teléfono solo los productos que cada vendedor había movido en el último año. Eran 900 en lugar de 4.200, y la búsqueda se volvió instantánea.

## Copiar con criterio

Mirar cómo lo resolvieron otros ahorra tiempo, y los patrones conocidos ayudan porque la gente ya los aprendió en otra parte. Antes de adoptar uno, pregunta qué problema resolvía allí, si es el mismo que tienes tú y si a sus usuarios les funciona. Verlo en una aplicación famosa solo demuestra que alguien lo publicó. En el capítulo 15 veremos qué pasó con varios de los ejemplos más admirados de hace una década.

### Para llevar a la práctica

1. Haz el ejercicio de las ocho ideas con tres personas de áreas distintas. Incluye a alguien que atienda clientes.
2. Toma un wireframe reciente y reemplaza todos los textos falsos por datos reales, con los extremos incluidos. Anota qué se rompe.
3. Dibuja los seis estados de tu pantalla más usada.
4. Muéstrale un wireframe a quien lo va a programar y pídele que te diga cómo funciona, sin explicarle nada. Lo que no logre contar es lo que falta anotar.

## Laboratorio 5. Un boceto a examen

![Boceto a mano de la pantalla de pedido con notas en rojo](img/boceto.png)

El boceto del laboratorio. Es feo a propósito y ya sirve para discutir.

**ChatGPT · 25 minutos · Archivo:** `boceto.png`, o una foto del tuyo

1. Mira el boceto durante un minuto y anota qué no podrías programar con lo que hay.
2. Adjunta la imagen y envía:

> Este es el boceto de una pantalla para una vendedora que toma pedidos de pie, con una mano y a veces sin señal. Describe primero lo que ves, sin interpretar. Después haz una lista de las decisiones que faltan para poder construirla, separando contenido, comportamiento y estados: vacío, cargando, con error y sin conexión. Termina con las cinco preguntas más importantes para la vendedora. No rediseñes la pantalla.

3. Comprueba si la descripción coincide con el dibujo. Si leyó mal algo, otra persona también podría leerlo mal.
4. Responde con lápiz, sobre el mismo papel, dos de las cinco preguntas.

**Lo lograste si** tu boceto ganó notas y no adornos.

---

[← Capítulo 6. Ordenar la casa](06-ordenar-la-casa.md) · [Índice](../README.md) · [Capítulo 8. Ponerle piel →](08-ponerle-piel.md)
