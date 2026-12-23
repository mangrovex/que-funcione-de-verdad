# Capítulo 6. Ordenar la casa

![Una estantería de ferretería bien ordenada](img/cap06.png)

El catálogo de El Estero tenía 4.200 productos en once familias. La clasificación la había hecho contabilidad, años atrás, para asignar cuentas. Era coherente, completa y perfectamente inútil para encontrar un codo de media pulgada, que vivía dentro de «Accesorios PVC presión, línea 3».

Organizar información es decidir cómo la va a buscar otra persona. Quien organiza conoce el contenido; quien busca, no. De esa diferencia nacen casi todos los menús incomprensibles.

## Qué es la arquitectura de la información

Es el diseño de la estructura: cómo se agrupan las cosas, cómo se llaman, cómo se llega a ellas y cómo sabe uno dónde está. En el mapa de Garrett ocupa el mismo plano que el diseño de interacción, porque ambos resuelven la estructura, una del lado del contenido y otra del lado de las tareas.

Tiene cuatro componentes que conviene pensar por separado:

- **Organización:** los criterios para agrupar.
- **Etiquetas:** los nombres.
- **Navegación:** los caminos.
- **Búsqueda:** el atajo para quien ya sabe qué quiere.

## Agrupar con un criterio, y que sea el del usuario

Hay muchas formas correctas de ordenar 4.200 productos: por familia contable, por marca, por material, por uso, por frecuencia de compra. Cada una responde a la pregunta de alguien.

| Criterio | A quién le sirve | Pregunta que responde |
| --- | --- | --- |
| Cuenta contable | Contabilidad | ¿Dónde lo registro? |
| Ubicación | Bodega | ¿En qué percha está? |
| Uso | Vendedores y clientes | ¿Qué necesito para instalar esto? |
| Frecuencia | Rosa | ¿Qué suele pedir don Julio? |

El error habitual es elegir una sola y obligar a todos a usarla. Los datos admiten varias clasificaciones a la vez. La interfaz de cada persona debería mostrar la suya.

El síntoma clásico de un mal criterio es el organigrama convertido en menú. Si para pedir vacaciones un empleado tiene que saber que ese trámite pertenece a «Bienestar» y no a «Nómina», el sistema le está pidiendo que conozca la estructura interna de la empresa.

## Preguntar a la gente cómo ordenaría

El ordenamiento de tarjetas, o *card sorting*, es barato y revelador. Se escribe cada elemento en una tarjeta y se pide a los participantes que las agrupen como les parezca lógico.

- **Abierto:** cada persona crea los grupos y les pone nombre. Sirve para descubrir.
- **Cerrado:** los grupos ya existen y la persona ubica las tarjetas. Sirve para comprobar.

Con treinta o cuarenta tarjetas basta; más cansan. El Nielsen Norman Group sugiere [al menos quince participantes por grupo de usuarios](https://nngroup.com/articles/how-many-test-users) para este ejercicio, bastantes más que en una prueba de usabilidad, porque aquí se buscan patrones de agrupación. Si solo consigues seis, hazlo igual y toma el resultado como una pista.

Mientras ordenan, escucha. Las dudas en voz alta («esto podría ir en los dos») señalan los lugares donde harán falta caminos cruzados.

Daniela pidió a los vendedores que ordenaran cuarenta productos. Ninguno los agrupó por material. Casi todos hicieron montones por trabajo: *agua*, *luz*, *pintar*, *pegar*. Y varios apartaron un montón sin que nadie se los pidiera: *lo que siempre sale*.

## Comprobar el árbol

La prueba de árbol hace el camino inverso. Se muestra solo la estructura de menús, sin diseño, y se pide encontrar algo: «Un cliente quiere pegar un tubo. ¿Dónde lo buscarías?». Se anota por dónde empezó cada persona, dónde dudó y si llegó.

El primer clic es el dato clave. Si la gente arranca por la rama equivocada, un botón más grande no la salvará; hay que cambiar los nombres o los grupos.

Estas dos pruebas se hacen antes de dibujar pantallas. Descubrir en un papel que nadie entiende «Transacciones» ahorra rediseñar todo lo que cuelga de ahí.

## Las palabras son interfaz

Ronda León dedica una de las actividades de la etapa de diseño a las etiquetas, y con razón: en un sistema de trabajo, la mayor parte de la interfaz son palabras.

Una buena etiqueta cumple tres condiciones. Usa el término que la persona ya usa. Se distingue de sus vecinas. Y promete exactamente lo que hay detrás.

| Etiqueta original | Problema | Propuesta |
| --- | --- | --- |
| Transacciones | Puede ser cualquier cosa | Pedidos |
| Procesar | No dice qué ocurrirá | Enviar a bodega |
| Gestión de terceros | Lenguaje de contabilidad | Clientes |
| Error 1042: dato no válido | Culpa sin ayudar | Falta la cantidad de los codos de media |

El último caso merece énfasis. Un mensaje de error es una pantalla que la persona lee en su peor momento. Debe decir qué pasó, dónde y qué hacer ahora, en ese orden y sin códigos en primer plano.

La solución más importante de El Estero salió de aquí, y no fue una pantalla: un diccionario de apodos. Cada producto conservó su nombre técnico y su código, y ganó una lista de «también le dicen». Los propios vendedores empezaron a llenarla. *Pega azul* llevó por fin al adhesivo para PVC.

## Navegar es saber tres cosas

En cualquier pantalla una persona debería poder contestar: ¿dónde estoy?, ¿qué puedo hacer aquí?, ¿cómo vuelvo? Las piezas habituales (menús, rutas de migas, filtros, enlaces relacionados) son maneras de responder a esas preguntas. Úsalas cuando hagan falta. Una aplicación de cinco pantallas no necesita migas de pan; un catálogo de 4.200 productos no se sostiene sin filtros.

Sobre la profundidad circula una regla famosa: nada debe estar a más de tres clics. La propia guía de UXPin recoge las críticas que ha recibido. La gente no cuenta clics; abandona cuando deja de estar segura de ir por buen camino. Cinco pasos evidentes cansan menos que dos pasos dudosos.

## Los flujos: de la estructura al movimiento

Un diagrama de flujo describe el recorrido por una tarea: pasos, decisiones y desvíos. Se dibuja antes que las pantallas, porque una pantalla bonita en un flujo equivocado sigue siendo un desvío.

El flujo del nuevo pedido, escrito como lista, quedó así:

1. Rosa abre la ficha del cliente. La aplicación propone el más cercano.
2. Aparece «lo de siempre», armado con los últimos pedidos.
3. Quita, agrega o cambia cantidades. Busca por apodo.
4. Lee el resumen en voz alta y confirma.
5. Si hay señal, el pedido se envía. Si no, queda guardado y se envía solo al recuperarla.

![El flujo viejo empezaba por el trámite; el nuevo, por el cliente](img/flujos-pedido.png)

*Los dos flujos de pedido de El Estero (caso ficticio)*

Son cinco pasos. El módulo anterior empezaba por la fecha, la sucursal, el tipo de documento y la forma de pago. Todos esos datos seguían haciendo falta y todos se podían deducir del cliente.

Al revisar un flujo, busca especialmente tres cosas: datos que el sistema ya conoce y vuelve a pedir, decisiones que se exigen antes de que la persona pueda tomarlas y callejones de los que solo se sale empezando otra vez.

### Para llevar a la práctica

1. Lee en voz alta el menú principal de tu sistema a alguien que no lo conozca. Pídele que diga qué espera encontrar en cada opción. Corrige las que falle.
2. Haz un ordenamiento abierto con treinta tarjetas y al menos cinco personas. Fíjate en los nombres que inventan.
3. Crea el diccionario de apodos de tu negocio. Empieza con los veinte términos que más se confunden.
4. Cuenta cuántos campos de tu formulario principal podría completar el propio sistema.

## Laboratorio 4. El diccionario de apodos

**ChatGPT · 40 minutos · Archivos:** `productos.csv` y `dictados.csv`

Trece frases tal como las dicta un cliente. Cuatro no se pueden resolver sin preguntar.

1. Resuelve cinco a mano para tomarle el pulso al problema.
2. Adjunta los dos archivos y envía:

> Relaciona cada dictado con un producto del catálogo. Devuelve una tabla con el dictado, el código, la cantidad con su unidad de venta y tu seguridad: alta, media o baja. Si hay más de un producto posible, no elijas: escríbelos todos y redacta la pregunta más corta que haría un vendedor para salir de la duda. No inventes códigos.

3. Revisa que cada código exista y que los casos ambiguos estén marcados.
4. Pide apodos para los nueve productos que no tienen ninguno. Llama *supuestos* a esos apodos hasta que un vendedor los confirme.

**Lo lograste si** «tubo de media, diez» quedó como duda. Diez tiras o diez paquetes: ahí está otra vez el error de Wilmer que verás en el capítulo 10.

---

[← Capítulo 5. Darle rostro a los datos](05-darle-rostro-a-los-datos.md) · [Índice](../README.md) · [Capítulo 7. Pensar con el lápiz →](07-pensar-con-el-lapiz.md)
