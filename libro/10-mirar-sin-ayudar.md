# Capítulo 10. Mirar sin ayudar

![Un ojo observa a alguien usar un teléfono](img/cap10.png)

Wilmer, vendedor con veinte años de ruta, tenía el prototipo en la mano. La tarea decía: el cliente quiere lo de siempre, más dos cajas de codos. Tocó, bajó, encontró los codos, escribió 2 y confirmó en cuarenta segundos. Sonrió. El equipo también.

Había pedido dos codos sueltos.

Daniela quiso decírselo y se contuvo. Le preguntó: «Si llega este pedido a la ferretería, ¿qué recibe el cliente?». Wilmer volvió a mirar. «Dos cajas», dijo. Tres de los cinco participantes de esa mañana cometieron el mismo error, y ninguno se dio cuenta. El prototipo no mostraba la unidad.

Por esa mañana la unidad aparece hoy junto al nombre, y el dibujo del capítulo 7 lleva la nota número 3.

## Qué es una prueba de usabilidad

Una persona representativa intenta hacer una tarea realista mientras alguien observa. Nada más. No es una demostración, no es una encuesta de satisfacción y no es un examen. Si hay examen, el examinado es el diseño.

Entrega algo que ninguna reunión puede dar: ver a alguien equivocarse con toda la razón.

## Cuántas personas

La cifra famosa es cinco. Viene de Jakob Nielsen y Tom Landauer, que calcularon que una prueba cualitativa con cinco participantes [encuentra alrededor del 85 % de los problemas](https://www.nngroup.com/articles/5-test-users-qual-quant/). La recomendación completa es menos citada y más valiosa: con presupuesto para quince personas, conviene hacer [tres rondas de cinco](https://www.nngroup.com/articles/why-You-only-need-to-test-with-5-users/), corrigiendo el diseño entre una y otra.

Hay que conocer la letra pequeña. El cálculo supone que cada problema tiene un 31 % de probabilidad de aparecer con cada participante. Para problemas más raros, el resultado cambia mucho:

![Cinco personas revelan lo frecuente, no lo raro](img/probabilidad.png)

*Cálculo propio con la fórmula de Nielsen y Landauer, de 1 a 15 personas*

Un estudio posterior con sesenta participantes mostró también cuánto influye la suerte: algunos grupos de cinco encontraron el 99 % de los problemas y [otros apenas el 55 %](https://pubmed.ncbi.nlm.nih.gov/14587545/).

Mi conclusión es práctica. Cinco personas por ronda son suficientes para encontrar los tropiezos comunes, siempre que haya varias rondas. No bastan para afirmar que un sistema es seguro ni para dar porcentajes. Si tienes públicos que se comportan de forma muy distinta, como Rosa y Carla, prueba con cada uno. Y si necesitas números, el Nielsen Norman Group habla de [veinte como mínimo](https://nngroup.com/articles/how-many-test-users) y de unas [cuarenta personas](https://www.nngroup.com/videos/test-5-users-qual-vs-quant/) para la mayoría de los estudios cuantitativos.

## Escribir buenas tareas

La tarea decide lo que vas a aprender. Dos distinciones de la guía de UXPin ayudan a redactarla.

**Directa o con escenario.** «Agrega dos cajas de codos» es directa. «Don Julio te pide lo de siempre y dos cajas de codos de media; hazle el pedido» tiene escenario. La segunda se parece más a la vida y suele dar mejores resultados. La primera sirve para comprobar un punto técnico.

**Cerrada o abierta.** La cerrada tiene un final correcto que permite saber si se logró. La abierta («averigua cómo le ha ido a este cliente») enseña cómo piensa la persona.

Un error frecuente es escribir en la tarea la palabra que está en el botón. Si el botón dice «Confirmar pedido» y la tarea pide «confirma el pedido», estás probando si la persona sabe leer.

## Preparar el prototipo

Para explorar se toleran las cajas grises. Para probar, los detalles falsos distraen:

- Textos reales, sin *lorem ipsum*.
- Nombres creíbles y sin chistes. Un cliente llamado «Pepito Prueba» le recuerda al participante que nada de eso importa.
- Precios, fechas y teléfonos verosímiles.
- Imágenes e iconos cuando ayuden a entender.

## Conducir la sesión

Una sesión de cuarenta minutos puede ir así:

1. **Bienvenida (5 min).** Explica que se prueba el diseño y no a la persona. Pide permiso para grabar.
2. **Contexto (5 min).** Que cuente cómo hace hoy ese trabajo.
3. **Tareas (20 min).** Tres o cuatro, de una en una, pidiéndole que piense en voz alta.
4. **Conversación (7 min).** Qué fue raro, qué esperaba, con qué lo compara.
5. **Cierre (3 min).** Agradece y explica qué se hará con lo aprendido.

Durante las tareas, el trabajo de quien modera consiste en resistir. Cuando la persona se atasca, el impulso de ayudar es enorme. Ese atasco es lo que viniste a buscar.

| Cuando la persona… | Di | Evita |
| --- | --- | --- |
| Se queda callada | ¿Qué estás mirando? | ¿Viste el botón de arriba? |
| Pregunta qué hace algo | ¿Qué crees que haría? | Eso es para guardar |
| Se disculpa por un error | Eso nos ayuda mucho | Tranquilo, le pasa a todos |
| Se sale del camino | ¿Qué esperabas encontrar ahí? | No, por ahí no es |

Para un prototipo es preferible una sesión moderada, porque habrá partes incompletas que solo una persona puede explicar. Presencial o a distancia depende de lo que quieras ver. Las manos, la postura y el sol no se ven en una videollamada.

## La lista antes de empezar

Treder comparte la suya, hecha con sus propios tropiezos. Esta la adapta a hoy:

- El prototipo abre en el dispositivo que se va a usar, sin tu sesión iniciada.
- La batería está llena y las notificaciones, apagadas.
- La grabación se probó con diez segundos de audio y pantalla.
- Hay un plan si no funciona la conexión.
- El consentimiento está firmado o grabado.
- Alguien toma notas y no es quien modera.
- Hiciste un ensayo completo con un compañero.

## De las observaciones a los arreglos

Terminada la última sesión, reúne al equipo ese mismo día. Cada observación se escribe como un hecho: «tres de cinco pidieron unidades creyendo que pedían cajas». Las soluciones vienen después.

Para priorizar, cruza dos preguntas: qué tan grave es para la persona y a cuántas les pasó.

| Gravedad | Qué significa | Qué hacer |
| --- | --- | --- |
| Crítica | No puede terminar, o termina mal sin saberlo | Corregir antes de seguir |
| Seria | Termina con mucho esfuerzo o ayuda | Corregir en esta ronda |
| Menor | Duda y se recupera | Anotar y agrupar |

El caso de Wilmer es crítico, aunque la tarea pareció un éxito y duró cuarenta segundos. Los errores silenciosos son los peores: nadie se queja hasta que llega el camión.

Corrige y vuelve a probar. La segunda ronda de El Estero fue ocho días después con otras cinco personas. Nadie confundió la unidad. Apareció otro problema, porque siempre aparece otro.

## Probar sin usuarios

Hay métodos que no requieren participantes, y Ronda León los incluye entre las técnicas de evaluación. En la **evaluación heurística**, varios especialistas revisan la interfaz contra principios conocidos: que el sistema informe lo que ocurre, que hable el lenguaje de la persona, que permita deshacer, que prevenga errores. En el **paseo cognitivo** se recorre una tarea paso a paso preguntando si alguien nuevo sabría qué hacer.

Son buenos para limpiar lo evidente antes de gastar la paciencia de los usuarios. No los reemplazan. Ningún especialista habría anticipado que un mismo apodo cambia de significado según el barrio.

### Para llevar a la práctica

1. Convoca a tres personas esta semana. Una tarea, veinte minutos cada una. El anexo B trae el guion.
2. Pide a quien programa y a quien aprueba el presupuesto que presencien una sesión en silencio. Vale más que cualquier informe.
3. Revisa la redacción de tus tareas y elimina las palabras que aparecen en la pantalla.

## Laboratorio 7. Los doce defectos

![Una pantalla de pedido con problemas de usabilidad y la pregunta: ¿qué problemas ves aquí?](img/doce-defectos.png)

Prototipo con defectos sembrados. Búscalos antes de pedir ayuda.

**Codex · 50 minutos · Archivo:** `prototipo_con_defectos.html`

1. Abre el prototipo y úsalo cinco minutos. Prueba con el teclado, con el código `P06`, con las palabras «pega azul» y con la cantidad −5. Apunta lo que encuentres.
2. Copia el archivo en una carpeta aparte, abre Codex ahí y pide:

> Revisa la usabilidad y la accesibilidad de este prototipo de pedidos para teléfono. No cambies nada todavía. Entrégame una lista por gravedad: qué le pasa a la persona, por qué ocurre y en qué línea está. Distingue lo que comprobaste de lo que supones. No propongas funciones nuevas.

3. Cruza las dos listas. ¿Quién notó que falta la unidad de venta? Es un defecto de contenido, invisible para quien solo revisa el código.
4. Elige los **tres** problemas más graves y pide que corrija solo esos.
5. Vuelve a probar el recorrido completo y pide a otra persona que haga un pedido.

**Lo lograste si** puedes defender por qué elegiste esos tres. Las doce respuestas están en `soluciones.md`.

---

[← Capítulo 9. Hacerlo tangible](09-hacerlo-tangible.md) · [Índice](../README.md) · [Capítulo 11. Medir lo que importa →](11-medir-lo-que-importa.md)
