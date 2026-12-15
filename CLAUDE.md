# Mapa del Circuito 98001091 (La Serenísima · Zona Sur)

Mapa web que usa Juan en el celular para hacer el recorrido de preventa.
Publicado con GitHub Pages en https://jam07446-source.github.io/1091/ (rama `main`, carpeta raíz).

## Cómo está armado
- `index.html` es una página con clave: adentro lleva el mapa completo **cifrado** (AES-GCM, clave derivada con PBKDF2-SHA256).
  El repositorio es público, así que **nunca subir el mapa sin cifrar** (tiene nombres, direcciones y teléfonos de clientes).
- La clave la sabe Juan. No escribirla en ningún archivo del repositorio.
- `herramientas/descifrar.py` saca el HTML original de `index.html` para editarlo.
- `herramientas/cifrar.py` vuelve a armar `index.html` a partir del HTML editado.

## Para hacer un cambio
1. `python3 herramientas/descifrar.py index.html /tmp/mapa.html CLAVE` (pedirle la clave a Juan si hace falta).
2. Editar `/tmp/mapa.html` (todo está en un solo archivo: datos en `const DATA=`, estilos y script).
3. Probar en un navegador (Playwright) con pantalla de celular.
4. `python3 herramientas/cifrar.py /tmp/mapa.html index.html CLAVE`, commit y push a `main`. En 1–2 minutos se ve en el link.

## Reglas de Juan
- El **orden de los clientes** en los datos base (`const DATA=`) queda exactamente como el original. Los cambios de día y los clientes nuevos los hace Juan desde el mapa ("📅 Cambiar día de pedido" y "➕ Agregar cliente nuevo") y se guardan aparte en `cambios.json`; no tocar la base para eso.
- La línea azul del día se dibuja **por calle** con OSRM (respeta manos y avenidas) siguiendo ese mismo orden; al abrir el mapa se calculan solos los 6 días (quedan guardados en el celular) y se recalcula si se corrige un pin. Sin internet, se usa la línea original punteada.
- Habla en castellano rioplatense; los botones y textos del mapa, en castellano.
- Se usa en el celular (pantallas angostas): todo grande, claro y fácil de tocar.

## Reparto del camión
Cada cierre de carga corresponde a un reparto (Juan lo confirmó con 5 clientes): 13:25 → 242 · 14:00 → 936 · 14:25 → 171 · 15:40 → 602.
En el mapa se calcula solo desde el cierre (`REPARTO` en el script).

## Qué tiene hoy
Pestañas LUN–SAB · pines por color de cierre de carga (13:25 / 14:00 / 14:25 / 15:40) con cuenta regresiva ·
ficha con semana Pedidos/Camión (Juan pidió "Pedidos" en vez de "Visita") y "pedido llega el…" · marcas de visitado por día (se borran solas al otro día; botón ✓ para ver u empezar de cero) ·
GPS con punto azul, "Más cerca tuyo" (Hoy / Todos los días), aviso de llegada y alerta de cierre ·
corregir ubicación de un pin (se guarda en el celular; la línea rehace solo los 2 tramos de ese cliente por calle, con OSRM, y el resto queda igual) · contactos .vcf · km reales por calle (OSRM; el total por calle se ve en el panel) · resumen del día para WhatsApp · buscador instantáneo (nombre que empieza con…, calle, código o reparto; todos los días; sin acentos) · reparto en la ficha y la leyenda · informe de km de la semana (por calle, día por día, con comparación y envío por WhatsApp). En "Km reales por calle" cada tramo #N → #N+1 se toca y se dibuja en el mapa (naranja); abajo queda una barra fija con ◀ / ▶ para pasar de tramo sin volver a la lista. Juan NO quiere km medidos con GPS en el informe.
Todos mis clientes (botón 📇 CLIENTES a la izquierda y en el panel): los 48 con días de Pedidos y de Entrega del camión, filtro por día, búsqueda y botón Copiar (texto para WhatsApp) · "N° de cliente" con ceros adelante (0070054821) en vez de "Cód." · botón WhatsApp solo con ícono (chat verde, chico), sin frase armada: abre el chat vacío; si no hay número, "＋ Número" deja asignarlo.

## Cambios desde el mapa (cambios.json)
- `cambios.json` (raíz del repo) guarda, **cifrado con la misma clave** (mismo formato que el mapa: s, i, c, n), lo que Juan cambia desde el celu o la compu: orden por día (`ord`, lista de N° de cliente por día 0=LUN…5=SAB), días del camión (`ent`), clientes nuevos (`nuevos`, mismas columnas que `DATA.cl` + cierre en la 13ª) y pines corregidos (`pos`).
- El mapa lo lee y lo escribe con la API de GitHub. Para escribir, cada dispositivo usa un token fine-grained (solo repo 1091, Contents: Read and write) que Juan pega una vez (botón ☁️ en el panel); se guarda solo en ese navegador. Sin token, los cambios quedan en ese dispositivo hasta conectarlo.
- Al cambiar un cliente de día o agregar uno, el mapa propone la parada con menos desvío (en línea recta) entre los clientes de ese día, y renumera el resto.
- El mismo panel ("📅 Cambiar día u orden") sirve para cambiar el orden dentro de un día: se elige otra parada (la lista muestra los números reales) y el resto se corre solo.
- Para ver qué cambió: `python3 herramientas/cambios.py cambios.json CLAVE`.
- El cargador (`cifrar.py`) deja la clave en `sessionStorage` (c98_ses) para que el mapa pueda cifrar los cambios.
