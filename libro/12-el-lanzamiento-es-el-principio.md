# Capítulo 12. El lanzamiento es el principio

![Un grifo riega una planta que crece por etapas](img/cap12.png)

Esta vez no hubo pastel. Cinco vendedores empezaron a usar la aplicación nueva un lunes, con Daniela en la camioneta de Rosa y el desarrollador disponible por teléfono. A las diez de la mañana ya había dos cosas por corregir. A las cuatro, una estaba corregida.

Treder cuenta que su equipo tenía una regla: quien diseña no abandona el proyecto al lanzarlo. El lanzamiento les parecía una ocasión para medir, y no para celebrar. Se puede celebrar, creo yo, con tal de que el equipo no se disuelva al día siguiente.

En muchos proyectos por contrato ocurre exactamente eso. El presupuesto termina con el acta de entrega, que es el momento en que por fin se empieza a saber algo.

## Reservar para después

La manera más simple de cambiarlo está en el plan. Reserva desde el inicio una parte del tiempo y del dinero para las semanas posteriores al lanzamiento, y ponle un nombre que nadie confunda con garantía. La garantía corrige lo que no cumple la especificación. La optimización corrige lo que sí la cumple y aun así no le sirve a la gente.

En la propuesta, eso se traduce en tres líneas: un piloto con pocas personas, un periodo de ajuste con fecha de inicio y fin, y las métricas que se revisarán al terminar.

## Los resultados del piloto

Después de cuatro semanas, la hoja de El Estero decía esto:

| Métrica | Partida | Meta | Resultado |
| --- | --- | --- | --- |
| Pedidos por la app (cinco vendedores) | Casi 0 % | 70 % | 76 % |
| Tiempo mediano por pedido repetido | 3 min | Menos de 2 min | 1 min 40 s |
| Pedidos corregidos por Carla | 9 de cada 100 | 3 de cada 100 | 5 de cada 100 |

Dos metas cumplidas y una no. El gerente quería extenderla a los catorce vendedores ese mismo viernes. El equipo le pidió una semana para entender los cinco pedidos que seguían fallando.

Revisaron todas las correcciones de esas cuatro semanas. La mitad provenía de productos parecidos con medidas distintas: codo de media y codo de tres cuartos, uno debajo del otro en la lista. Cambiaron una sola cosa: la medida pasó a mostrarse primero y más grande. Dos semanas después se corrigían tres de cada cien.

## Una función brillante que bajó las ventas

Treder relata con franqueza un caso de su propia empresa que vale la pena estudiar. Querían que los usuarios invitaran a sus amigos, así que ofrecieron días adicionales de prueba gratuita a cambio de invitaciones. Lo construyeron en tres días.

La primera semana pareció un éxito: el 36 % de los usuarios nuevos usó la función, con unas tres invitaciones cada uno. Solo el 5 % de los invitados se registró. Luego cayeron las ventas.

Hagamos una cuenta que el libro no hace. De cada 100 usuarios nuevos, 36 enviaban unas 108 invitaciones, y de ellas salían entre cinco y seis registros. El beneficio era pequeño. El costo, en cambio, estaba escondido en otra parte: con más días gratis, la gente aplazaba la decisión de comprar.

Lo descubrieron porque miraban a la vez el comportamiento y el dinero, y porque llamaron a los usuarios para preguntar. Cambiaron el momento en que aparecía la oferta, añadieron plantillas para que los nuevos empezaran con algo hecho y las ventas se recuperaron.

La lección es doble. Una función puede ser muy usada y hacer daño. Y el daño puede aparecer lejos del lugar donde estás mirando.

## Qué mejorar primero

La lista de mejoras siempre es más larga que el tiempo. Un orden razonable, que parte del que propone Treder:

1. **Lo que hace que la gente se vaya**, o vuelva al método anterior.
2. **Lo que produce errores silenciosos**, aunque nadie se queje.
3. **Lo barato con alta probabilidad de acertar.**
4. **Lo caro con gran beneficio**, después de probarlo con un prototipo.

![Primero, lo barato que evita errores](img/prioridades.png)

*Mejoras de El Estero según costo y beneficio (caso ficticio)*

Y en último lugar, lo que solo le molesta al equipo. Quien trabaja todos los días en un producto se cansa de verlo mucho antes que sus usuarios. La guía de wireframing lo advierte: cambiar no es lo mismo que mejorar. Rediseñar por aburrimiento obliga a todos a aprender otra vez, sin ganar nada.

## Saber parar

Optimizar no tiene un final natural, así que hay que ponérselo. Estima tres cosas: cuánto cuesta, cuánto podría ganarse y qué probabilidad hay de acertar.

Treder da un ejemplo: tres horas de diseño y cinco de desarrollo, a 100 dólares la hora, cuestan 800 dólares, y la mejora aportaría 200 al mes. Él comenta que se empezaría a ganar después de un mes. Conviene rehacer la cuenta: con esas cifras, la inversión se recupera a los **cuatro meses**. Y si la probabilidad de acertar es del 50 %, el beneficio esperado baja a 100 dólares mensuales y la recuperación se va a ocho.

|  | Si aciertas seguro | Si aciertas la mitad de las veces |
| --- | --- | --- |
| Costo | 800 | 800 |
| Beneficio mensual esperado | 200 | 100 |
| Meses para recuperar | 4 | 8 |

El número final importa menos que el ejercicio. Obliga a decir en voz alta cuánto confías en tu idea.

Para cuando la siguiente mejora cueste más de lo que razonablemente puede devolver. Entonces pasa la métrica a revisión mensual y dedica el equipo a otro problema. Volverás si algo se mueve.

## Quitar también es diseñar

Cada función que nadie usa cobra alquiler: ocupa espacio, complica las pruebas y distrae. Una vez al año, revisa lo que no se ha usado y retíralo con aviso.

Antes de quitar algo, averigua quién lo usa aunque sea una sola vez. El reporte que abre una persona cada diciembre puede ser el que se entrega a la autoridad tributaria.

### Para llevar a la práctica

1. Agrega a tu próxima propuesta un periodo de ajuste posterior al lanzamiento, con métricas y fecha de cierre.
2. Haz la cuenta de costo, beneficio y probabilidad para las tres mejoras más pedidas. Compara el orden que resulta con el orden actual.
3. Busca una función con mucho uso y pregúntate qué podría estar empeorando.
4. Propón una lista de tres cosas para retirar este semestre.

## Laboratorio 9. Una calculadora para decidir

**Codex · 40 minutos · Necesitas:** una carpeta vacía

1. Haz a mano la cuenta del ejemplo: 800 de costo, 200 de beneficio mensual y 50 % de probabilidad.
2. Encarga la herramienta:

> Crea en un solo archivo HTML, sin servicios externos, una calculadora para comparar hasta cinco mejoras. Cada una tiene nombre, costo, beneficio mensual si funciona y probabilidad de acertar, de 0 a 100 %. Muestra el beneficio mensual esperado y los meses para recuperar la inversión, y ordena la lista de menor a mayor plazo. Si el beneficio esperado es cero, escribe «No se recupera». Explica con palabras cualquier dato no válido. Antes de terminar, comprueba estos casos: 800, 200 y 100 % da 4 meses; 800, 200 y 50 % da 8 meses; 800, 200 y 0 % no se recupera.

3. Repite tú las tres comprobaciones. No aceptes un «todo funciona» sin verlo.
4. Llévala a la próxima reunión con tres mejoras reales. Pide a cada persona que escriba su probabilidad **antes** de oír las demás.

**Lo lograste si** la conversación pasó de «yo creo» a «¿por qué tú pones 80 y yo 30?».

---

[← Capítulo 11. Medir lo que importa](11-medir-lo-que-importa.md) · [Índice](../README.md) · [Capítulo 13. El oficio y el equipo →](13-el-oficio-y-el-equipo.md)
