# Capítulo 9. Hacerlo tangible

![Alguien usa un teléfono mientras otra persona, tras una cortina, hace el trabajo](img/cap09.png)

Nadie compra un carro mirando el plano. Se sienta, ajusta el retrovisor, gira la llave. En un minuto sabe cosas que ningún folleto le habría dicho.

Un prototipo hace eso con un producto que todavía no existe. Simula la interacción lo suficiente para que alguien pueda usarlo, equivocarse y dejarnos ver dónde.

## Por qué vale la pena

La guía de prototipado de UXPin reúne varias razones. Tres pesan más en la práctica.

**Acaba con las interpretaciones.** «El sistema permitirá repetir pedidos anteriores» puede significar seis cosas. Un prototipo significa una.

**Falla barato.** Descubrir que nadie ve el botón cuesta una tarde. Descubrirlo después de programar, probar y capacitar cuesta bastante más.

**Cambia la conversación.** Ante un documento, la gente opina sobre el documento. Ante algo que se puede tocar, cuenta su trabajo: «ah, pero cuando el cliente debe plata, eso no me dejaría».

La guía menciona también cifras de un caso en el que prototipar mejoró las estimaciones y redujo las dudas y los errores posteriores. Son alentadoras y provienen de un solo caso, así que no las tomes como una promesa para tu proyecto.

## La fidelidad correcta

Un prototipo puede parecerse mucho o poco al producto final, y puede funcionar mucho o poco. Son dos perillas independientes. Fred Beecher, citado en la guía, sostiene que no hay fidelidad alta ni baja, sino adecuada.

![Sube solo la fidelidad que tu pregunta necesita](img/fidelidad.png)

*Cuatro formas de combinar aspecto y funcionamiento, elaboración propia sobre la idea de Fred Beecher*

Lee el cuadro por las preguntas, no por las técnicas. Si tu duda es si el flujo se entiende, el color no ayuda a resolverla y cuesta horas. Si tu duda es si se puede leer al sol, el papel no sirve de nada.

Hay además un efecto psicológico que conviene aprovechar. Un prototipo tosco invita a criticar, porque se nota que está a medias. Uno muy pulido intimida: la gente señala detalles y calla los problemas de fondo por no arruinar tanto trabajo.

## Prototipos de papel

Se dibuja cada pantalla en una hoja, los menús en tiras y los mensajes en notas adhesivas. Una persona hace de computadora: cuando el participante toca un botón con el dedo, ella cambia la hoja sin hablar. Otra persona observa y toma notas.

Suena infantil y funciona muy bien durante los primeros minutos de vida de una idea. Para que salga bien:

- Prepara un escenario con datos creíbles.
- Ensaya antes. Una computadora humana que duda confunde al participante.
- No expliques. Si pregunta qué hace un botón, devuélvele la pregunta: «¿qué esperarías?».

Tiene límites. No todos los diseñadores lo aprecian; la guía recoge la opinión de Jake Knapp, que lo considera una pérdida de tiempo. Su crítica tiene fondo: ante el papel, la persona imagina el producto y opina sobre lo que imaginó. Úsalo para comprobar si una idea se entiende. No esperes de él reacciones espontáneas ni datos sobre velocidad.

## El mago de Oz

En esta técnica el participante cree usar un sistema que funciona, y detrás de la cortina hay una persona haciendo el trabajo. Sirve para probar lo costoso antes de construirlo.

La guía cuenta que los comienzos de Groupon fueron parecidos: un sitio sencillo por delante y cupones enviados a mano por detrás. La idea se comprobó antes de automatizarla.

El Estero la usó con la búsqueda por apodos. Durante dos días, tres vendedores escribieron los pedidos tal como se los dictaban, y Carla, desde la oficina, devolvía la lista con los productos correctos, como si fuera el sistema. Salieron dos aprendizajes. Con unos 150 apodos se cubría la gran mayoría de los pedidos. Y a veces el mismo apodo significaba dos cosas según el barrio.

Una precaución ética: si hay personas leyendo lo que el participante cree que lee una máquina, díselo al terminar y no uses la técnica con información delicada.

## Presentaciones, código y herramientas

Para un prototipo digital hay tres caminos:

| Camino | Conviene cuando | Cuidado con |
| --- | --- | --- |
| Programa de presentaciones | Hay que mostrar un recorrido mañana y nadie conoce otra cosa | Los flujos con muchas ramas se vuelven un laberinto |
| Herramienta de prototipado | Hay que probar con usuarios e iterar varias veces | Terminar aprendiendo la herramienta en lugar del problema |
| Código | La duda es técnica: velocidad, conexión, cámara, volumen de datos | Encariñarse y convertir el borrador en producto |

El último riesgo es el más serio. Un prototipo en código se parece tanto a un sistema que alguien preguntará: «si ya funciona, ¿por qué no lo lanzamos?». Decide desde el principio si es desechable y dilo en voz alta. Si es desechable, tíralo. Si no lo es, constrúyelo desde el primer día con la calidad de lo definitivo.

El camino del código ya no está reservado a quien programa. Agentes como Codex construyen un prototipo que funciona a partir de una descripción y de un boceto. Eso vuelve aún más tentador confundir el borrador con el producto. El capítulo 14 trae un encargo de ejemplo.

## Qué prototipar y cuándo parar

Prototipar todo es otra forma de no terminar nunca. La guía propone apoyarse en la conocida proporción 80/20: una parte pequeña de las funciones concentra la mayor parte del uso. Tómala como una orientación y comprueba con tus datos cuál es esa parte.

Una lista breve para elegir:

1. Lo que se usa todos los días.
2. Lo que, si falla, hace que la persona vuelva al método viejo.
3. Lo que el equipo no ha hecho nunca.
4. Lo que genera más discusión.

Para de prototipar cuando ya no aprendes nada que cambie una decisión. Los detalles menores se resuelven durante la construcción.

Primero recorre la superficie completa sin profundidad, para ver si el conjunto tiene sentido. Después escoge un camino y llévalo hasta el final, con sus errores y excepciones. El Estero hizo primero siete pantallas muy simples y luego una sola tarea completa: tomar un pedido repetido, sin señal, con un producto cambiado.

## Movimiento con motivo

Las animaciones suelen dejarse para el final o agregarse como adorno. Tienen una función: explicar qué cambió. Una fila que se desliza al borrarse enseña a dónde fue. Un botón que cambia al tocarlo confirma que el sistema recibió la orden.

Cuanto más corta, mejor. Y respeta a quien configura su dispositivo para reducir el movimiento, porque a algunas personas les provoca mareo.

Microinteracciones se llama a estos momentos mínimos: silenciar el teléfono, marcar algo como hecho, enviar. La guía les augura un gran futuro. Su valor en un sistema de trabajo se resume en que la persona nunca se quede preguntándose «¿se guardó?».

### Para llevar a la práctica

1. Escribe la pregunta que tu próximo prototipo debe responder. Ubícala en el cuadro y quita todo lo que esa pregunta no necesite.
2. Prueba una función cara con el mago de Oz durante un día antes de pedir su estimación.
3. Haz un prototipo de papel del flujo más discutido de tu proyecto y pruébalo esa misma tarde con dos personas.
4. Escribe en la primera pantalla de cada prototipo: «Borrador para probar. Se descartará».

## Laboratorio 6. Una pantalla que funciona

**Codex · 60 a 90 minutos · Archivos:** `escenario.md`, `productos.csv` y `boceto.png`

1. Crea una carpeta nueva y copia en ella solo esos tres archivos. Abre Codex en esa carpeta.
2. Pide primero un plan:

> Lee los tres archivos. Vas a crear un prototipo desechable, en un solo archivo HTML que funcione sin conexión y sin servicios externos. Todavía no escribas código: dime qué entendiste, qué dudas tienes y qué dejarás fuera.

3. Responde sus dudas y encarga la construcción:

> Constrúyelo. La persona debe poder cumplir el escenario completo. Busca por nombre, apodo o código, sin distinguir mayúsculas ni tildes. Muestra siempre la unidad de venta. Rechaza cantidades negativas o con texto y explica cómo corregirlas. Sin señal, guarda el pedido y dilo. Añade un botón para simular que la señal va y vuelve. Usa grises, etiquetas visibles, contraste alto y botones de al menos 48 píxeles. Al terminar, recorre el escenario tú mismo y dime qué comprobaste y qué no pudiste comprobar.

4. Haz tú el pedido del escenario. El total correcto es **80,65 dólares**.
5. Intenta romperlo: busca una palabra que no exista, deja el pedido vacío, escribe −3, corta la señal y recárgalo.
6. Compara con `prototipo_referencia.html`. No tiene que verse igual; tiene que resolver lo mismo.

**Lo lograste si** alguien que no conoce el proyecto termina el pedido sin que le expliques nada.

---

[← Capítulo 8. Ponerle piel](08-ponerle-piel.md) · [Índice](../README.md) · [Capítulo 10. Mirar sin ayudar →](10-mirar-sin-ayudar.md)
