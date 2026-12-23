# Capítulo 1. Nadie quiere usar tu pantalla

![Una persona se aleja de un formulario enorme y resuelve por chat](img/cap01.png)

El gerente de Distribuidora El Estero estaba contento. Después de cinco meses, el nuevo módulo de pedidos móviles estaba en producción. Los vendedores ya no tendrían que mandar pedidos por WhatsApp para que tres asistentes los volvieran a digitar en el sistema. El proveedor entregó lo acordado, el acta se firmó y hubo pastel.

Tres semanas después, casi todos los pedidos volvían a llegar por WhatsApp.

El módulo no tenía errores graves. Pedía diecisiete campos obligatorios, buscaba productos por código interno y necesitaba conexión permanente. Todo eso estaba en la especificación. Lo que no estaba en la especificación era Rosa, vendedora de ruta, de pie frente a un mostrador, con el dueño de la ferretería dictándole el pedido mientras atiende a otro cliente.

## Funciona, pero no funciona

Marcin Treder, fundador de UXPin, distingue entre lo que funciona *técnicamente* y lo que funciona *de verdad*. Lo primero se verifica contra un documento. Lo segundo se verifica contra una persona: ¿logró lo que venía a hacer?, ¿volvería a hacerlo así?

La diferencia parece obvia escrita en un papel. En los proyectos se pierde con facilidad, porque el documento está en la reunión y la persona no. El contrato habla de funciones entregadas. El cronograma habla de fechas. Nadie en la mesa representa a Rosa.

La experiencia de usuario es la disciplina que la sienta a la mesa.

## Una definición que sirva para trabajar

La norma ISO 9241-210 define la experiencia de usuario como [las percepciones y respuestas de una persona](https://en.wikipedia.org/wiki/User_experience) que resultan de usar un producto, un sistema o un servicio, o de anticipar que lo va a usar. Dos detalles de esa definición importan mucho.

El primero es que la experiencia ocurre en la persona. Una pantalla no tiene experiencia; quien la mira, sí. Por eso el mismo sistema puede ser cómodo para la asistente que lo usa ocho horas al día e insoportable para el vendedor que lo abre cuatro minutos.

El segundo es que empieza antes del primer clic y sigue después del último. Rosa ya tiene una opinión del módulo nuevo cuando recuerda cómo le fue con el anterior. Y la sigue formando el jueves, cuando el camión llega con la caja equivocada.

Para el trabajo diario conviene una versión más corta:

> Diseñar experiencia de usuario es entender un problema de una persona y cambiar, para bien, lo que esa persona puede hacer.

Treder insiste en este punto: diseñar una experiencia es planear un cambio de comportamiento, y un cambio de comportamiento se puede observar y medir. Si nada cambia en lo que la gente hace, el diseño no ha ocurrido todavía, aunque los archivos estén impecables.

## Usable es el piso

Mucha gente llegó a la experiencia de usuario desde la usabilidad, y a menudo se confunden. La usabilidad pregunta si alguien puede completar una tarea con eficacia, con eficiencia y sin frustrarse. Es una pregunta necesaria. También es incompleta.

Piensa en una puerta. Un especialista en usabilidad se asegura de que la manija se entienda y gire bien. Quien diseña la experiencia pregunta además a dónde lleva la puerta, quién pasa por ella con las manos ocupadas, qué siente al entrar y si hacía falta una puerta.

Andrea Cantú lo explica con capas concéntricas, apoyada en un esquema del Nielsen Norman Group: en el centro está lo útil, alrededor lo usable, luego lo deseable, y el conjunto forma la experiencia. El orden es importante:

| Capa | Pregunta | En el módulo de El Estero |
| --- | --- | --- |
| Útil | ¿Resuelve algo que me importa? | Sí: evita digitar dos veces cada pedido |
| Usable | ¿Puedo hacerlo sin pelear? | No: exige códigos que nadie recuerda |
| Deseable | ¿Prefiero hacerlo así? | No: WhatsApp es más rápido y todos lo tienen |

El módulo era útil para la empresa. Para Rosa era un trámite más. Esa asimetría hunde muchos sistemas internos: el beneficio lo recibe la gerencia y el esfuerzo lo pone la persona que usa la pantalla.

## Lo que UX no es

Conviene despejar cuatro confusiones que aparecen en casi cualquier proyecto.

**No es el diseño visual.** El color y la tipografía son la parte que se ve, y se deciden mejor cuando lo demás ya está resuelto. Pedirle a alguien de UX que «lo ponga bonito» al final es como llamar al arquitecto para escoger las cortinas.

**No es hacer wireframes.** Dibujar cajas grises es una técnica. Se puede dominar la técnica y no haber hablado jamás con un usuario.

**No es una fase.** No cabe entre «análisis» y «desarrollo» en un diagrama de Gantt. Hay decisiones de experiencia en el contrato, en el modelo de datos, en el mensaje de error y en la forma de capacitar.

**No es darle al usuario lo que pide.** Las personas describen soluciones con las palabras que conocen. Rosa pidió «que se pueda mandar una foto del pedido». Su problema era otro, y lo encontraremos en el capítulo 4.

## ¿Por qué invertir en esto?

Cantú da cinco razones para diseñar la experiencia; entre ellas, la ventaja competitiva, la recomendación de los usuarios contentos y un argumento sencillo: todos queremos una vida más fácil. Para un proyecto de software empresarial añadiría tres muy concretas.

- **La adopción es el retorno.** Un sistema que la gente esquiva cuesta lo mismo que uno que la gente usa, y además obliga a mantener el proceso viejo en paralelo.
- **Los cambios tempranos son baratos.** Mover una caja en un papel toma segundos. Mover un campo que ya tiene datos, reportes e integraciones puede tomar semanas.
- **La confianza se gasta.** Cada lanzamiento fallido hace más difícil el siguiente. El tercer sistema nuevo del año recibe a usuarios que aprendieron a esperar a que pase la moda.

Cantú sostiene también que hacerlo bien cuesta casi lo mismo. Matizaría esa idea: al principio cuesta algo más, porque hay que investigar, probar y rehacer. La cuenta sale a favor cuando incluyes lo que cuesta corregir tarde, que es justo la parte que casi nadie anota en el presupuesto.

### Para llevar a la práctica

1. Elige un sistema que uses por obligación. Escribe qué te resuelve, qué te cuesta y qué atajo has inventado para evitarlo. Ese atajo es información de diseño.
2. Toma el último proyecto que entregaste. Para cada función importante, anota si funciona técnicamente y cómo sabes que funciona de verdad. Si la segunda columna queda vacía, ya tienes por dónde empezar.
3. Pregunta en tu próxima reunión de proyecto: ¿quién en esta mesa va a usar esto todos los días? Si la respuesta es «nadie», sigue leyendo.

---

[← Antes de empezar](00-antes-de-empezar.md) · [Índice](../README.md) · [Capítulo 2. El mapa completo →](02-el-mapa-completo.md)
