# Capítulo 2. El mapa completo

![Un mapa plegado con una ruta que termina en un destino](img/cap02.png)

Cuando un proyecto sale mal, la discusión suele ocurrir en el lugar equivocado. En El Estero, la primera reunión después del fracaso duró dos horas y trató sobre el tamaño de los botones. Los botones eran pequeños, es cierto. Agrandarlos no habría traído de vuelta a ningún vendedor.

Para saber en qué nivel está un problema hace falta un mapa. Uno de los más útiles lo publicó Jesse James Garrett en marzo del año 2000, en una sola página, y más tarde lo desarrolló en un libro.

## Cinco planos, de abajo hacia arriba

Garrett separa las decisiones de un producto digital en capas que van de lo abstracto a lo concreto. Su lámina original nombra los elementos de cada capa; los nombres con los que hoy se conocen los planos (estrategia, alcance, estructura, esqueleto y superficie) son los de su libro.

![Cada plano se apoya en el que tiene debajo](img/planos.png)

*Los cinco planos de la experiencia, elaboración propia a partir de Garrett*

La lectura es sencilla: lo que decides abajo limita lo que puedes hacer arriba. Una superficie hermosa no rescata una estrategia equivocada.

**Estrategia.** Aquí se encuentran dos fuerzas: lo que el negocio quiere conseguir y lo que las personas necesitan. En El Estero solo se escribió la primera. «Eliminar la doble digitación» es un objetivo legítimo de la empresa y no describe ninguna necesidad de Rosa.

**Alcance.** Qué hace el producto y qué contenidos maneja. Es también la lista de lo que queda fuera, que suele ser la más valiosa y la menos escrita.

**Estructura.** Cómo se encadenan las acciones y cómo se organiza la información. Si para cambiar una cantidad hay que borrar la línea y volver a crearla, el problema está aquí.

**Esqueleto.** Qué va en cada pantalla, en qué orden y con qué peso. Es el territorio del wireframe.

**Superficie.** Lo que se ve y se lee. Llega al final del proceso y es lo primero que percibe el usuario; de ahí la confusión.

## Una dualidad que sigue viva

Garrett dibujó su modelo partido por la mitad. De un lado, el producto como herramienta: alguien viene a *hacer* algo. Del otro, como espacio de información: alguien viene a *saber* algo. En el año 2000 esa división ayudaba a ordenar el vocabulario de una web que era a la vez documento y programa.

Casi cualquier sistema actual mezcla las dos mitades. La aplicación de pedidos es una herramienta mientras Rosa registra cantidades, y un espacio de información cuando consulta si hay existencias o qué llevó el cliente el mes pasado. Preguntarse «¿aquí la persona viene a hacer o a saber?» sigue siendo una forma rápida de decidir qué debe mandar en cada pantalla.

El propio autor advierte los límites de su lámina: no describe un proceso de trabajo ni reparte roles. Es un mapa de decisiones. Que los planos estén apilados no obliga a terminar uno para tocar el siguiente. En la práctica se avanza en varios a la vez, con una condición: no cerrar un plano mientras el de abajo siga abierto.

## Tres círculos y una palabra

El segundo instrumento viene de Peter Morville, y Rodrigo Ronda León lo usa como base de su metodología. Todo proyecto se ubica en el cruce de tres círculos:

- **Usuarios:** quiénes son, qué saben, qué intentan.
- **Contenido:** qué información existe, en qué estado y quién la cuida.
- **Contexto:** el negocio, la cultura, la tecnología, el dinero y las reglas.

De ahí sale la palabra que Ronda León presenta como lema de la profesión: *depende*. No hay un número correcto de campos en un formulario ni una posición correcta para el menú. Hay decisiones adecuadas para estos usuarios, con este contenido, en este contexto.

«Depende» puede ser una respuesta perezosa o una muy profesional. La diferencia está en lo que viene después. «Depende» a secas cierra la conversación. «Depende de si el vendedor tiene señal en la ruta; averigüémoslo el martes» la abre.

## El diseñador como mediador

Ronda León compara el trabajo de diseño con un proceso de comunicación: de un lado, el cliente que encarga; del otro, el usuario que recibe; en medio, alguien que busca el equilibrio. La comparación explica buena parte de las tensiones del oficio.

Quien encarga el producto y quien lo usa casi nunca son la misma persona. El gerente de El Estero quería diecisiete campos porque cada área había pedido los suyos: crédito, bodega, facturación, estadística. Cada campo tenía un dueño con un buen motivo. Ninguno de esos dueños llenaba el formulario.

Mediar no significa darle la razón al usuario en todo. Crédito necesita de verdad la forma de pago. Significa hacer visible el costo de cada pedido y preguntar si hay otra manera: ¿puede el sistema deducir ese dato?, ¿puede completarlo otra persona después?, ¿qué pasaría si no lo tuviéramos?

## Cómo diagnosticar con el mapa

Ante un problema concreto, recorre los planos desde abajo y detente en el primero que falle.

| Síntoma | Pregunta | Plano probable |
| --- | --- | --- |
| Lo usan solo cuando alguien los obliga | ¿Qué gana la persona al usarlo? | Estrategia |
| Lo combinan con una hoja de cálculo | ¿Qué hace la hoja que aquí falta? | Alcance |
| Se pierden a mitad de la tarea | ¿El orden del sistema es el orden del trabajo? | Estructura |
| Preguntan dónde está algo que está a la vista | ¿Compite con demasiadas cosas? | Esqueleto |
| Dudan de si un texto se puede tocar | ¿Se ve como lo que es? | Superficie |

En El Estero, el síntoma era el primero de la tabla. La reunión de los botones trabajaba cuatro pisos más arriba.

### Para llevar a la práctica

1. Toma tres quejas recientes sobre un sistema tuyo y ubícalas en la tabla. Fíjate en si todas las soluciones propuestas hasta hoy apuntaban a la superficie.
2. Escribe en dos columnas los objetivos del negocio y las necesidades de los usuarios. Marca los pares que se apoyan entre sí y los que chocan. Los choques son tu agenda de diseño.
3. La próxima vez que respondas «depende», completa la frase con lo que necesitas averiguar y con una fecha.

---

[← Capítulo 1. Nadie quiere usar tu pantalla](01-nadie-quiere-usar-tu-pantalla.md) · [Índice](../README.md) · [Capítulo 3. El problema antes que la pantalla →](03-el-problema-antes-que-la-pantalla.md)
