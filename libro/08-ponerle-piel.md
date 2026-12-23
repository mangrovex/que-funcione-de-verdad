# Capítulo 8. Ponerle piel

![Una brocha pinta media pantalla que antes era solo un plano](img/cap08.png)

La primera vez que el gerente de El Estero vio el wireframe preguntó si la aplicación iba a ser gris. No era una pregunta tonta. Para quien no trabaja en esto, un dibujo gris parece un producto gris.

El mockup responde a esa pregunta. Muestra cómo se verá el producto: colores, letras, iconos, espacios, fotografías. Sigue siendo una imagen quieta, y ahí está su límite.

## Tres palabras que se confunden

Buena parte de los malentendidos de un proyecto nace de llamar igual a cosas distintas. Las guías de UXPin insisten en separarlas, y la distinción cabe en una tabla:

|  | Wireframe | Mockup | Prototipo |
| --- | --- | --- | --- |
| Responde a | ¿Qué va dónde? | ¿Cómo se ve? | ¿Cómo se usa? |
| Aspecto | Esquemático | Cercano al final | Cualquiera |
| ¿Responde al tocarlo? | No | No | Sí |
| Sirve para acordar | Estructura y prioridad | Estilo y tono | Flujo y comportamiento |
| Riesgo si se usa mal | Que parezca pobre | Que parezca terminado | Que parezca real |

La última fila es la más práctica. Antes de enseñar cualquiera de los tres, di qué es y qué clase de opinión necesitas.

![La misma pantalla de pedido en grises y con diseño visual](img/grises-y-diseno.png)

La misma pantalla de Rosa con dos pieles. Cambian la jerarquía, el color y el tono; el contenido y el orden son idénticos.

## Para qué sirve el diseño visual

El aspecto cumple un trabajo. Dirige la mirada, distingue lo que se puede tocar, agrupa lo que va junto y transmite confianza. Cinco recursos hacen casi todo:

**Jerarquía.** En cada pantalla hay una cosa más importante que las demás. Si al entrecerrar los ojos no se distingue cuál es, no hay jerarquía. En la pantalla de Rosa es la lista del pedido, seguida del botón de confirmar.

**Contraste.** Lo distinto llama la atención. Si todo está resaltado, nada lo está. Reserva el color más fuerte para la acción principal.

**Color.** Asigna un significado a cada uno y respétalo. Si el rojo es error, no puede ser también la marca de una oferta. Y no confíes un mensaje solo al color: hay personas que no lo distinguen y pantallas a pleno sol donde nadie lo distingue.

**Tipografía.** Una familia y tres o cuatro tamaños son suficientes para un sistema de trabajo. La legibilidad manda sobre la personalidad.

**Espacio.** El aire separa y agrupa mejor que las líneas. Dos elementos cercanos se leen como parientes.

Hay un sexto recurso que suele quedar fuera de las listas: **el tono de los textos**. «Pedido guardado. Lo enviaremos cuando vuelva la señal» tranquiliza. «Operación encolada» no.

## La mirada recorre, no lee

Los estudios de seguimiento ocular que citan las guías describen dos recorridos frecuentes: en forma de F cuando hay mucho texto y en forma de Z cuando hay poco. Conviene tomarlos como una tendencia de quien está hojeando, y no como una plantilla. La consecuencia útil es otra: las primeras palabras de cada línea pesan más. Escribe «Falta la cantidad» y no «Se ha detectado que en el registro falta la cantidad».

## Ser accesible es diseñar bien

Los materiales de base de este libro apenas mencionan la accesibilidad. Es su omisión más importante.

Las Pautas de Accesibilidad para el Contenido Web, conocidas como WCAG, van por la versión 2.2, publicada por el W3C en [octubre de 2023](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) y convertida en [norma ISO en 2025](https://www.w3.org/WAI/news/2025-10-21/wcag22-iso). No hay que memorizarlas para empezar. Estas comprobaciones cubren mucho terreno:

- El texto normal tiene un contraste mínimo de 4,5 a 1 con su fondo; el texto grande, de 3 a 1.
- Las zonas que se tocan miden al menos 24 por 24 píxeles CSS o tienen separación suficiente. Para usar con el pulgar y en movimiento, conviene ir bastante más allá.
- Todo se puede hacer con el teclado, y se ve en qué elemento está uno.
- Cada campo tiene una etiqueta visible. El texto gris dentro del campo no la sustituye, porque desaparece al escribir.
- Los errores se explican con palabras, además del color.
- Las imágenes que informan tienen un texto alternativo.

Esto beneficia a mucha más gente que a quien tiene una discapacidad permanente. Rosa, a mediodía, con el sol sobre la pantalla y una sola mano, tiene una limitación temporal muy parecida a varias permanentes.

## Cuánta fidelidad

Hay dos escuelas. Una lleva el mockup hasta el último píxel, porque así se decide todo con calma y quien programa recibe una referencia exacta. La otra se queda a medio camino, porque de todos modos habrá que reconstruirlo en código y algunas decisiones se toman mejor allí.

Una regla intermedia funciona bien en sistemas de trabajo: lleva al detalle **una** pantalla representativa y usa piezas repetidas para el resto. El detalle completo de treinta pantallas es un lujo que se vuelve obsoleto la semana siguiente.

Sobre las herramientas pasa lo mismo que con los wireframes. Un editor gráfico da control fino; una herramienta de diseño de interfaces permite reutilizar componentes y colaborar; el código muestra desde el primer día lo que es posible. Elige según quién tenga que trabajar después con el archivo.

## Presentar un mockup sin naufragar

Una imagen bonita atrae opiniones sobre la imagen. «¿Y si el azul fuera más azul?» Para recibir comentarios útiles hay que preparar el terreno:

1. Empieza por el problema y el escenario. Todavía no enseñes la pantalla.
2. Muestra el recorrido en orden, como si fueras Rosa.
3. Di qué está decidido, qué está abierto y sobre qué quieres opinión.
4. Pregunta «¿esto le ayuda a Rosa a no equivocarse?» y evita «¿les gusta?».
5. Cuando alguien proponga una solución, busca el problema que hay detrás: «¿qué te preocupa que pase?».

Las guías advierten contra el diseño por comité, y con razón: una pantalla que contenta a ocho gerencias termina teniendo diecisiete campos. Escuchar a todos es compatible con que decida una sola persona. Conviene que se sepa quién es antes de la reunión.

## De las pantallas a la guía de estilo

Cada vez que decides un color, un margen o la forma de un botón, esa decisión puede quedar anotada. Con capturas del mockup y notas breves se arma una primera guía de estilo casi sin trabajo adicional. UXPin propone justamente eso: recortar el mockup para fabricarla.

Empieza con lo que más se repite: colores con su significado, tamaños de texto, botones y sus estados, campos con sus errores, mensajes. Cuando esas piezas existan también en código, con el mismo nombre, tendrás el inicio de un sistema de diseño. El beneficio más visible es la consistencia, y hay otro que se nota cada semana: el equipo deja de discutir lo ya decidido.

Consistente no quiere decir idéntico. La lista de Rosa y la de Carla usan los mismos colores y palabras. La de Rosa tiene filas altas para el pulgar; la de Carla, filas compactas para ver cuarenta pedidos de un vistazo.

### Para llevar a la práctica

1. Entrecierra los ojos frente a tu pantalla principal. Anota qué se ve primero, segundo y tercero, y compáralo con lo que debería verse.
2. Mide el contraste de tus textos grises con un verificador en línea. Los grises claros son el incumplimiento más frecuente y el más fácil de corregir.
3. Usa tu aplicación en la calle, al sol, con una mano.
4. Reescribe cinco mensajes del sistema como se los dirías a alguien en persona.

---

[← Capítulo 7. Pensar con el lápiz](07-pensar-con-el-lapiz.md) · [Índice](../README.md) · [Capítulo 9. Hacerlo tangible →](09-hacerlo-tangible.md)
