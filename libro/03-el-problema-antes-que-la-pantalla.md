# Capítulo 3. El problema antes que la pantalla

![Una lupa sobre la fuga de una tubería](img/cap03.png)

Un proyecto de software suele nacer con la solución puesta. «Necesitamos una app de pedidos.» «Queremos un tablero.» «Hay que ponerle inteligencia artificial.» La frase llega con presupuesto y fecha, y desde ese momento todo el equipo trabaja en el *cómo*.

Este capítulo propone detenerse un momento en una frase distinta.

## Cliente, problema, solución

Treder recomienda describir cualquier producto con una hipótesis de tres partes: para **quién** es, qué **problema** tiene y qué **solución** se le ofrece. Cabe en una oración:

> Para \[personas concretas\] que \[problema observado\], \[producto\] ofrece \[solución\], de modo que \[cambio esperado\].

La última parte, el cambio esperado, es un agregado de este libro. Obliga a decir desde el inicio qué se vería distinto si la hipótesis fuera cierta, y prepara el terreno para medir.

La palabra que más pesa aquí es *hipótesis*. Antes de que alguien use el producto, cada una de las tres partes es una apuesta. Puedes haber elegido mal a las personas, entendido mal el problema o acertado en ambos y fallado en la solución. Separarlas permite saber cuál corregir sin tirar todo.

Veamos la frase que el proyecto de El Estero tenía sin haberla escrito nunca:

> Para la empresa, que paga por digitar dos veces cada pedido, el módulo móvil ofrece un formulario que alimenta directamente el sistema.

El «quién» es la empresa. Rosa no aparece. Ahora una versión que la incluye, todavía sin comprobar:

> Para los vendedores de ruta, que toman pedidos de pie y apurados mientras el cliente les dicta, la nueva aplicación ofrece armar el pedido en menos tiempo del que toma escribirlo en WhatsApp, de modo que dejen de usar WhatsApp por decisión propia.

Fíjate en lo que cambió. Hay un rival con nombre (WhatsApp), una vara (menos tiempo) y una prueba de éxito que no depende de una circular interna (por decisión propia).

## El costo de decir «todos»

En el prólogo del libro de Treder, Indi Young cuenta que pregunta a los emprendedores para quién es su idea y que durante años la respuesta habitual fue «para todo el mundo». Entre las empresas pasa algo parecido: el sistema es «para los usuarios».

«Usuarios» esconde a personas con intereses distintos. En un pedido de El Estero participan al menos cinco:

- Rosa, que lo toma en la calle.
- Don Julio, dueño de la ferretería, que lo dicta.
- Carla, asistente de ventas, que lo digita y corrige.
- Quien aprueba el crédito.
- Quien arma la caja en la bodega.

Diseñar para los cinco a la vez produce diecisiete campos. Hay que elegir quién está en el centro de cada pantalla y atender a los demás sin cargarle el costo a esa persona. Elegir no es abandonar: Carla tendrá su propia pantalla, pensada para revisar cuarenta pedidos seguidos, algo que Rosa no hace nunca.

## Problemas bien contados

Un problema bien formulado describe una situación, no la ausencia de tu solución. «No tienen una app» no es un problema. Tampoco «falta automatizar». Una prueba rápida: si al leer la frase solo se te ocurre una solución posible, probablemente escribiste la solución disfrazada.

| Solución disfrazada | Problema |
| --- | --- |
| No hay un tablero de ventas | El jefe se entera el lunes de lo que falló el miércoles |
| Falta un botón para duplicar | Cada semana se vuelve a escribir casi el mismo pedido |
| El sistema no envía alertas | Nadie sabe que un pedido quedó detenido hasta que el cliente llama |

Los problemas de la derecha admiten varias respuestas, y algunas no requieren software.

## El lienzo: negocio y diseño en la misma hoja

Un producto que nadie paga deja de existir, por agradable que sea. Treder defiende que la experiencia no puede diseñarse de espaldas al modelo de negocio, y sugiere trabajar con dos herramientas conocidas: el lienzo de modelo de negocio de Alex Osterwalder y el Lean Canvas, la adaptación de Ash Maurya para productos en etapa temprana.

Ambas ponen en una hoja lo que suele vivir en documentos separados: a quién se atiende, con qué propuesta, por qué canales, con qué costos y con qué ingresos. Para un sistema interno, donde nadie «compra», basta una versión reducida de seis preguntas:

1. ¿Quién lo usa y quién lo paga?
2. ¿Qué problema tiene cada uno?
3. ¿Con qué lo resuelven hoy? (Ese es tu competidor, aunque sea un cuaderno.)
4. ¿Qué ofrecemos que sea claramente mejor?
5. ¿Qué número debería moverse si acertamos?
6. ¿Qué nos costaría descubrir que nos equivocamos?

La tercera pregunta merece tiempo. El competidor de casi todo sistema empresarial es una combinación de hoja de cálculo, mensajería y memoria. Son rivales temibles: gratis, flexibles y conocidos. Si tu producto exige más esfuerzo que ellos, perderá, aunque tenga mejores reportes.

El lienzo se llena en equipo, con lápiz y con la expectativa de tacharlo. Si después de un mes sigue intacto, lo más probable es que nadie lo haya puesto a prueba.

## Expectativas además de metas

La guía de wireframing de UXPin recomienda acordar, junto con los objetivos, cómo va a ser el proceso: qué pasos habrá, quién participa en cada uno, cuándo y con qué nivel de detalle. Parece administrativo y evita muchos conflictos. Buena parte de las peleas de un proyecto surgen porque alguien esperaba ver una pantalla terminada y recibió un boceto, o porque una gerencia creyó que aún podía opinar cuando el equipo ya estaba programando.

Antes de diseñar, deja por escrito tres cosas: qué decisión se tomará en cada revisión, quién la toma y qué cosas ya no se discutirán después.

### Para llevar a la práctica

1. Escribe la hipótesis de tu proyecto en una oración, con el cambio esperado al final. Pide a dos compañeros que la escriban sin ver la tuya. Compara: las diferencias son malentendidos que todavía salen gratis.
2. Subraya en tu documento de requisitos cada frase que describa una solución. Al lado, escribe el problema que intenta resolver. Si no lo encuentras, pregunta a quien la pidió.
3. Anota con qué resuelven hoy el problema tus usuarios y qué tiene esa forma de bueno. Tu diseño debe conservarlo.

## Laboratorio 1. Interroga tu hipótesis

**ChatGPT · 20 minutos · Necesitas:** la hipótesis que escribiste en el primer ejercicio.

1. Antes de abrir el asistente, anota tres razones por las que tu hipótesis podría ser falsa.
2. Envía esta petición:

> Esta es la hipótesis de mi producto: \[hipótesis\]. Actúa como un colega escéptico. Enumera los supuestos que tendrían que ser ciertos para que funcione y ordénalos por el daño que haría cada uno si fuera falso. Para los tres primeros, propón la forma más barata de comprobarlo con personas reales en menos de una semana. No me digas si la idea te parece buena.

3. Compara su lista con la tuya. Marca lo que él no podía saber y lo que tú no habías visto.
4. Elige **un** supuesto y ponle fecha a la comprobación.

**Lo lograste si** cada comprobación habla de observar o preguntar a alguien, y ninguna consiste en volver a consultar al asistente.

---

[← Capítulo 2. El mapa completo](02-el-mapa-completo.md) · [Índice](../README.md) · [Capítulo 4. Salir a conversar →](04-salir-a-conversar.md)
