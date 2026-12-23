# Capítulo 11. Medir lo que importa

![Un manómetro mide la presión de una tubería entre dos gráficos](img/cap11.png)

A los dos meses de lanzar el primer módulo, el proveedor presentó un informe. Decía que el 100 % de los vendedores había iniciado sesión. Era verdad. Habían entrado una vez, el día de la capacitación.

Un número puede ser exacto y no servir para nada. Este capítulo trata de cómo elegir los que sirven.

## Para qué se mide

Se mide para decidir. Si ningún valor posible de una métrica cambiaría lo que vas a hacer mañana, no la necesitas.

Este filtro, aplicado con honestidad, elimina la mayoría de los tableros. También libera de la culpa de no medirlo todo. Treder lo plantea como una ventaja de los equipos pequeños: no pueden permitirse acumular datos, así que se concentran.

## Métricas de vanidad

Llamamos así a las que suben solas y hacen sentir bien. Páginas vistas, usuarios registrados, descargas, inicios de sesión. Treder cuenta un caso propio, más sutil: medían cuántos proyectos tenían comentarios, creyendo medir colaboración, hasta que notaron que muchos usuarios colaboraban por otras vías. El número no permitía decidir nada y lo eliminaron.

| Vanidad | Por qué engaña | Mejor pregunta |
| --- | --- | --- |
| Usuarios que iniciaron sesión | La capacitación obligaba a entrar | ¿Qué parte de los pedidos entra por la app? |
| Tiempo en la aplicación | Más tiempo puede ser más confusión | ¿Cuánto toma un pedido completo? |
| Pedidos totales registrados | Crece con la empresa | ¿Cuántos llegan sin que nadie los corrija? |
| Funciones entregadas | Mide al proveedor | ¿Cuáles se usan cada semana? |

El tiempo es el ejemplo más claro. En una red social, más minutos pueden ser un éxito. En un sistema de trabajo casi siempre son un costo.

## Dos familias que se necesitan

Treder separa las métricas **económicas**, que muestran la salud del negocio, de las **de comportamiento**, que muestran lo que hacen las personas. Por separado cuentan media historia. Si los pedidos con error bajan y las ventas también, algo pasa que la primera cifra no explica.

Para elegirlas, parte de la tarea principal y hazte cuatro preguntas:

1. **¿Lo logran?** Porcentaje de tareas terminadas correctamente.
2. **¿Con cuánto esfuerzo?** Tiempo y pasos.
3. **¿Qué sale mal?** Tipo y cantidad de errores.
4. **¿Vuelven?** Uso repetido por decisión propia.

Y enlaza cada una con el resultado de negocio que debería mover. El Estero terminó con una hoja de cinco filas:

| Métrica | Punto de partida | Meta del piloto | Qué decisión informa |
| --- | --- | --- | --- |
| Pedidos que entran por la app | Casi 0 % | 70 % | Si se extiende a todos los vendedores |
| Tiempo mediano por pedido repetido | 3 min en WhatsApp | Menos de 2 min | Si «lo de siempre» cumple su trabajo |
| Pedidos corregidos por Carla | 9 de cada 100 | 3 de cada 100 | Si hay que revisar unidades y apodos |
| Horas diarias de digitación | 12 | 4 | Si se recupera la inversión |
| Reclamos por producto equivocado | Sin registro | Registrar primero | Ninguna todavía |

La segunda fila trae un detalle importante: la comparación es contra WhatsApp, que es el competidor. El módulo antiguo ya había perdido.

La última fila también enseña. Con frecuencia no existe el punto de partida. Medir cómo están las cosas antes de cambiarlas es la tarea que más se olvida y la única que no se puede hacer después.

## Cuidado con el promedio

Si nueve pedidos toman un minuto y uno toma veintiuno, el promedio es de tres minutos. Nadie tuvo una experiencia de tres minutos.

Mira la mediana para saber qué le pasa a la mayoría y los casos extremos para saber a quién estás dejando atrás. Ese pedido de veintiún minutos tiene una historia. Llama a la persona y pregunta.

## Los números dicen qué; las personas dicen por qué

En la segunda semana del piloto, la hoja mostró que los pedidos sin señal tardaban el doble en confirmarse. Los datos no explicaban la causa. Una conversación de diez minutos, sí: Wilmer no confiaba en que el pedido quedara guardado, así que esperaba junto a la puerta hasta ver que se enviaba.

No había nada lento. Faltaba una frase: «Guardado en el teléfono. Se enviará solo».

Por eso conviene un ritmo que combine ambas fuentes. Treder describe el suyo: pruebas de usabilidad cada mes y entrevistas cada dos semanas. Tú puedes empezar con menos. Lo que importa es que tenga fecha fija y no dependa de que alguien se acuerde.

## Que las cifras circulen

Treder relata que, cuando por fin instalaron sus métricas, nadie las miraba. Lo que cambió la situación fue revisarlas cada semana contra una meta. El aprendizaje es general: una métrica sin reunión es decoración.

Una revisión semanal de quince minutos necesita tres preguntas:

- ¿Qué se movió?
- ¿Por qué creemos que fue?
- ¿Qué vamos a hacer antes del próximo lunes, y quién?

Si la tercera queda en blanco tres semanas seguidas, cambia de métrica.

## Experimentos y tamaño

Una prueba A/B muestra dos versiones a grupos distintos elegidos al azar y compara el resultado. Es excelente para sitios con mucho tráfico. Con catorce vendedores no hay manera de sacar una conclusión estadística: la diferencia entre un grupo de siete y otro puede deberse a que en uno está Wilmer.

En sistemas internos suele dar mejor resultado un piloto: pocas personas, un periodo acordado, medición antes y después, y conversaciones frecuentes. Presenta sus resultados como lo que son, una evidencia razonable y no una demostración.

## Medir sin vigilar

Registrar lo que hace la gente en un sistema de trabajo es delicado. La misma cifra que sirve para mejorar una pantalla puede servir para sancionar a una persona, y todos lo saben.

Tres reglas sanas:

- Explica qué se registra y para qué.
- Informa por grupos, no por nombres, cuando el objetivo sea mejorar el producto.
- No uses jamás los datos de una prueba para evaluar el desempeño. Lo harás una sola vez, porque después nadie volverá a equivocarse frente a ti.

### Para llevar a la práctica

1. Imprime tu tablero actual. Junto a cada número escribe la última decisión que provocó. Tacha los que no tengan ninguna.
2. Mide hoy, con un reloj, la tarea que piensas mejorar. Guarda ese dato con fecha.
3. Elige una sola métrica de comportamiento y una sola de negocio para los próximos tres meses. Ponlas en la agenda de los lunes.

## Laboratorio 8. Interroga los datos del piloto

**ChatGPT · 45 minutos · Archivo:** `pedidos_piloto.csv`, con 850 pedidos ficticios de cinco vendedores

El archivo trae a propósito valores extremos y huecos.

1. Adjunta el archivo y pide primero el estado de los datos:

> Describe este archivo antes de analizarlo: cuántas filas tiene, qué significa cada columna, qué valores faltan y cuáles parecen extraños. No elimines nada sin decírmelo.

2. Pide después las cifras:

> Calcula con código y muéstrame cómo lo hiciste: 1) el porcentaje de pedidos que entró por la app; 2) la mediana y la media de segundos en los pedidos repetidos por la app, y por qué difieren; 3) el porcentaje de pedidos corregidos en cada canal y el motivo principal en la app; 4) la mediana de los pedidos repetidos por la app, con y sin señal, comparando las semanas 1 y 2 con las 3 y 4. Separa lo que muestran los datos de lo que solo se puede suponer.

3. Contrasta tus resultados:

| Pregunta | Resultado correcto |
| --- | --- |
| Pedidos por la app | 646 de 850: 76 % |
| Pedidos repetidos por la app | Mediana 100 s, media 122 s |
| Corregidos en la app | 32 de 646: 5 % |
| Corregidos en WhatsApp | 18 de 204: 8,8 % |
| Motivo principal en la app | Medidas parecidas: 16 de 32 |
| Sin señal, semanas 1 y 2 | Mediana 187,5 s |
| Sin señal, semanas 3 y 4 | Mediana 91 s |

4. Pregúntate qué cambió en la tercera semana. El archivo no lo dice.

**Lo lograste si** tu conclusión sobre la señal termina en una pregunta para Wilmer y no en una causa inventada.

---

[← Capítulo 10. Mirar sin ayudar](10-mirar-sin-ayudar.md) · [Índice](../README.md) · [Capítulo 12. El lanzamiento es el principio →](12-el-lanzamiento-es-el-principio.md)
