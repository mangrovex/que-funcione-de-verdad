# Capítulo 14. El taller de hoy: ChatGPT y Codex

![Un tablero de taller con llave, lápiz, globo de conversación y terminal](img/cap14.png)

Daniela intentó seguir al pie de la letra uno de los libros de este oficio. Buscó el programa que recomendaba para grabar las pruebas: ya no se vendía. Buscó el de los prototipos: había cerrado. El de las videollamadas, también. Al final grabó con el teléfono, y la prueba salió bien.

La anécdota resume este capítulo. Las tareas del oficio siguen siendo las mismas y casi todas las herramientas con las que se enseñaron han cambiado. Lo que sigue describe la situación a diciembre de 2026 y envejecerá también. Quédate con la columna de las tareas.

## Qué usar en lugar de lo que ya no está

| Tarea | Lo que recomendaban las fuentes | Situación actual | Qué usar hoy |
| --- | --- | --- | --- |
| Entrevistar a distancia | Skype | [Retirado en mayo de 2025](https://support.microsoft.com/en-gb/skype) | Cualquier videollamada que grabe con permiso |
| Grabar pruebas en Mac | Silverback | [No se vende desde mayo de 2019](https://silverbackapp.com/) | El grabador de pantalla del sistema y un teléfono |
| Wireframes en el escritorio | Balsamiq | La versión de escritorio [deja de venderse el 31 de diciembre de 2026](https://balsamiq.com/blog/the-future-of-balsamiq-for-desktop), con soporte hasta fines de 2027 | Papel, Balsamiq Cloud o Figma |
| Prototipos enlazados | InVision | [Cerró a fines de 2024](https://invisionapp.com/inside-design/invision-design-collaboration-services-shutdown) | Figma, UXPin o Axure RP; Codex si hace falta que funcione de verdad |
| Mockups | Photoshop y Sketch | Siguen activos; [Sketch solo funciona en Mac](https://apps.apple.com/app/id1667260533) | Figma si el equipo mezcla sistemas |
| Analítica web | Google Analytics clásico | [Dejó de procesar datos en julio de 2023](https://support.google.com/analytics/answer/9973999?authuser=7) | Google Analytics 4, o los datos de tu propio sistema |
| Ordenar notas y redactar guiones | Trabajo manual | Sigue siendo válido | ChatGPT como ayudante, con revisión humana |

Si trabajas con un equipo o un sistema operativo antiguo, prefiere lo que se abre en el navegador. Y evita instalar un programa abandonado: además de fallar, deja de recibir correcciones de seguridad.

## Dos ayudantes distintos

**ChatGPT** es un asistente de conversación. Lee textos y archivos, compara, resume, redacta y propone. En este oficio sirve sobre todo antes y después de la pantalla: preparar la investigación y dar sentido a lo que se encontró.

**Codex** es el agente de programación de OpenAI. Trabaja sobre una carpeta con archivos: los lee, los modifica y ejecuta órdenes. Tiene aplicación de escritorio para [macOS y Windows](https://developers.openai.com/codex/app), y se usa también desde la terminal, el editor de código y la web. Aquí sirve para convertir una idea en algo que se puede tocar.

Una regla para elegir: si el resultado es un texto o una decisión, conversa con ChatGPT. Si el resultado es algo que debe funcionar, encárgaselo a Codex.

![Los asistentes aceleran el trabajo; las personas lo comprueban](img/a-quien-acudir.png)

*A quién acudir según lo que necesitas*

Hay otros asistentes con capacidades parecidas, y las instrucciones de este capítulo valen también para ellos. Lo que aquí se enseña es a pedir bien y a comprobar.

## ChatGPT en cada etapa

| Etapa | Pídele | No le pidas |
| --- | --- | --- |
| Problema | Que busque supuestos ocultos en tu hipótesis | Que te confirme que la idea es buena |
| Investigación | Que detecte preguntas que inducen la respuesta | Que conteste como si fuera el usuario |
| Análisis | Que agrupe notas y cite la frase que apoya cada grupo | Que invente porcentajes a partir de cinco entrevistas |
| Arquitectura | Nombres alternativos para una etiqueta | Que decida cuál entiende la gente |
| Textos | Tres versiones de un mensaje de error | El texto final sin leerlo |
| Pruebas | Que señale tareas que delatan la respuesta | Que diagnostique sin haber visto la sesión |
| Métricas | Que calcule sobre tu archivo y explique cómo lo hizo | Que explique la causa sin hablar con nadie |

La columna de la derecha tiene un hilo común. Un asistente trabaja con lo que le das y con lo que es habitual. Lo que buscas en la investigación suele ser lo que no es habitual.

**Una petición que funciona** tiene cuatro partes: contexto, material, encargo y límites. Compara:

> Analiza estas entrevistas.

> Estas son las notas de cinco visitas a vendedores de ruta de una distribuidora de ferretería. Quitamos los nombres. Agrupa las observaciones que hablan del mismo problema. Para cada grupo escribe una frase, cita textualmente las notas que la apoyan e indica cuántas personas lo mencionaron. Separa lo que está en las notas de lo que tú interpretas. Si algo aparece una sola vez y te parece importante, ponlo aparte. No propongas soluciones.

La segunda exige pruebas. Con la cita delante puedes volver a la nota original y comprobarla. Hazlo siempre con las que vayan a cambiar una decisión, porque estos asistentes a veces atribuyen frases que nadie dijo.

## Codex para prototipar

En el capítulo 9 el código aparecía como el camino para resolver dudas técnicas. Exigía saber programar y pedía días. Con un agente, una persona de negocio puede tener en una tarde un prototipo que busca, calcula y guarda.

Para la pantalla de Rosa, el encargo sería parecido a este:

> Crea un prototipo desechable de una pantalla de pedidos para teléfono, en HTML, CSS y JavaScript, sin servicios externos.
>
> Quién lo usa: una vendedora de pie, con una mano, a pleno sol y a veces sin señal.
>
> Qué debe hacer: mostrar «lo de siempre» con tres productos, buscar por nombre técnico o apodo, cambiar cantidades, enseñar la unidad de venta junto al nombre y confirmar. Sin conexión, debe guardar el pedido y decirlo con claridad.
>
> Datos: usa los treinta productos ficticios del archivo productos.csv.
>
> Aspecto: grises, sin logotipo. Botones grandes, contraste alto y etiquetas visibles.
>
> Antes de escribir código, dime qué has entendido y qué dudas tienes. Al terminar, explícame cómo abrirlo y qué comprobaste.

El encargo no menciona ninguna tecnología complicada. Dice quién, en qué situación, con qué datos y cómo se sabrá que está bien. Son los mismos ingredientes del escenario del capítulo 5. Quien hizo bien la investigación ya tiene escrita la mitad.

La petición de grises es intencional. Sin ella, el resultado llegará con un aspecto tan acabado que alguien querrá lanzarlo el viernes.

Si tu equipo diseña en Figma, puede conectarlo con Codex: la integración lleva detalles de un diseño [al código y también en sentido contrario](https://openai.com/index/figma-partnership), convirtiendo una interfaz programada en un diseño editable. Es útil cuando ya hay componentes acordados. Para explorar una idea suelta, sobra.

## Una vuelta completa

Así se vería una semana de El Estero con estas herramientas:

1. **Lunes.** Daniela acompaña a Rosa. Nadie la reemplaza en eso.
2. **Lunes por la tarde.** Quita nombres de las notas y le pide a ChatGPT que las agrupe con citas. Revisa cada grupo contra la libreta y corrige dos.
3. **Martes.** El equipo boceta en papel y elige un flujo.
4. **Miércoles.** Codex arma el prototipo a partir del escenario y de una foto del boceto. El desarrollador lo mira durante media hora y señala lo que no sería viable.
5. **Jueves.** Cinco vendedores lo prueban. Aparece el error de las cajas y las unidades.
6. **Jueves por la tarde.** Codex corrige la pantalla en minutos.
7. **Viernes.** Dos vendedores más prueban la versión nueva.

Lo que se acorta es el tramo entre la idea y la prueba. Ese tiempo conviene gastarlo en una ronda más con personas, y no en quince pantallas adicionales que nadie pidió.

## Revisar lo que entregan

Un resultado fluido parece correcto. Antes de usarlo, comprueba:

- **Procedencia.** ¿De qué nota, dato o fuente sale cada afirmación?
- **Extremos.** ¿Qué pasa con la lista vacía, el nombre larguísimo, la cantidad cero?
- **Accesibilidad.** Contraste, teclado, etiquetas y tamaño táctil. Pídelo y después mídelo.
- **Añadidos.** ¿Metió funciones que nadie encargó? Quítalas.
- **Originalidad.** ¿Se parece demasiado a un producto conocido?
- **Seguridad.** Un prototipo generado no debe conectarse a datos reales ni publicarse sin la revisión de alguien que sepa programar.

Con Codex hay una precaución adicional, porque actúa sobre tus archivos. Dale una carpeta aparte con una copia, conserva las confirmaciones que pide antes de actuar y no le entregues contraseñas ni acceso a sistemas en producción.

## Qué no debe salir de la empresa

Las notas de una entrevista contienen datos personales. Antes de pegarlas en cualquier asistente:

1. Quita nombres, teléfonos, cédulas y todo lo que permita reconocer a alguien. Usa «Vendedor 1».
2. Comprueba que el permiso que firmó la persona cubre ese uso. Si no lo cubre, pídelo de nuevo.
3. Revisa la configuración. En los planes individuales de ChatGPT, OpenAI [puede usar el contenido para entrenar sus modelos](https://help.openai.com/en-us/articles/5722486-how-your-data-is-used-to-improve-model-performance) si no desactivas la opción «Mejorar el modelo para todos» en los controles de datos. Esa preferencia se aplica también a Codex con una cuenta personal. En los planes para empresas, el uso para entrenamiento está desactivado por defecto.
4. Pregunta qué permite tu organización. Desactivar una casilla no sustituye a una política.

### Para llevar a la práctica

1. Haz inventario de las herramientas de tu equipo. Marca las que ya no reciben actualizaciones y exporta lo que guardan.
2. Agrupa a mano las notas de una visita. Después pídeselo a ChatGPT con el modelo de petición de este capítulo y compara. Fíjate en lo que él no vio y en lo que no viste tú.
3. Prototipa con Codex una sola tarea, en grises y con datos ficticios. Pruébala con tres personas antes de pedir la segunda pantalla.
4. Mide cuánto tiempo ahorraste y decide en qué conversación con usuarios lo vas a invertir.

## Laboratorio 10. La vuelta completa

**ChatGPT y Codex · una semana, a ratos · Necesitas:** un problema de tu trabajo y tres personas que lo vivan

| Paso | Con quién | Qué debe quedar |
| --- | --- | --- |
| 1. Observa a dos personas haciendo la tarea | Tú | Diez hechos con frases textuales |
| 2. Quita nombres y agrupa | Tú y ChatGPT | Tres problemas con sus citas |
| 3. Escribe la hipótesis y un escenario | Tú; ChatGPT cuestiona | Media página |
| 4. Boceta ocho ideas y elige una | Tu equipo, en papel | Una foto |
| 5. Construye una sola tarea | Codex | Un prototipo gris con datos ficticios |
| 6. Prueba con tres personas | Tú, sin ayudar | Problemas por gravedad |
| 7. Corrige lo crítico | Codex | Una segunda versión |
| 8. Prueba con alguien nuevo | Tú | Una decisión: seguir, cambiar o parar |

Lleva una bitácora de cuatro columnas: qué pediste, qué recibiste, qué corregiste y qué aprendiste de una persona. Al final compara las dos últimas.

**Lo lograste si** cambiaste de opinión al menos una vez, y el motivo fue algo que hizo alguien delante de ti.

---

[← Capítulo 13. El oficio y el equipo](13-el-oficio-y-el-equipo.md) · [Índice](../README.md) · [Capítulo 15. Lo que cambió y lo que no →](15-lo-que-cambio-y-lo-que-no.md)
