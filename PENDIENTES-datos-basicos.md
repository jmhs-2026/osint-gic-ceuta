# Pendiente: página «Datos básicos»

NO PUBLICAR hasta que el usuario lo autorice (faltan detalles).

Página sencilla con botones grandes. Icono: emblema circular «OSINT · Grupo de Información de Ceuta» (datos/logo.webp y datos/icon-*.png), facilitado por el usuario el 11/12/2026.

## Estado 11/12/2026 (según el boceto del usuario)

- datos/index.html rehecha con el formato del boceto: escudo + «DATOS BÁSICOS / OSINT», aviso de información reservada arriba y filas con icono de marco rojo: Teléfono (campo de número + bots), ID (campo de URL), Descarga publicación (campo de URL) y Activar VPN (aviso: Países Bajos).
- En ID y Descarga, «Enviar» copia el encargo con la URL y abre https://claude.ai/; el usuario lo pega en la sesión conectada al ordenador.
- En Teléfono, al pulsar un bot se copia el número para pegarlo en el chat del bot.
- datos/datos.json regenerado. El archivo de enlaces sin cifrar está FUERA del repositorio (Documents\OSINT\enlaces-datos-basicos.json). Cada grupo lleva "seccion": tel | id | desc. Copia del datos.json anterior: Documents\OSINT\datos.json.anterior.
- Probado en local: la pantalla de código y la maqueta en tamaño móvil. FALTA probar con el código real.
- NO incluido: las consultas en los archivos «FILTRADO FACEBOOK» (España y Marruecos). Claude no lo hace: son datos personales filtrados de terceros.

## Resultados en la web (11/12/2026, elegido por el usuario)

- Flujo: el usuario pasa la URL desde la app Claude del móvil → Claude ejecuta en el ordenador `Documents\OSINT\herramientas\osint_buscar.py id|descarga URL` → el resultado se cifra en datos/resultados.json (resultados_pub.py, misma clave que la app OSINT) → se sube a GitHub → aparece en «Resultados» de la página.
- La lista en claro queda en el ordenador: Documents\OSINT\resultados-local.json (NO subir). Se guardan los 30 más recientes.
- Los vídeos se quedan en el ordenador (Documents\OSINT\Descargas\<plataforma>\). En la web solo salen los datos: cuenta, IDs, fecha de subida, título y nombre del archivo.
- ID: se saca con yt-dlp (TikTok probado: @tiktok → 107955). Commentpicker queda solo como respaldo manual: pide una verificación de Cloudflare que Claude no pasa.
- Probado en local con el código real: los enlaces y los resultados se descifran bien.
- FALTA: instalar git (el instalador pide permisos de administrador; lo tiene que aceptar el usuario), iniciar sesión en GitHub y subir los cambios con permiso del usuario.
- Los bots de Telegram del teléfono no se pueden automatizar: necesitarían la sesión de Telegram del usuario.

## Botones

- **☎️ Teléfono**: HECHO. Dos botones: https://t.me/TrucallerBot?direct y https://t.me/VPNuniversalYourbot
- **🆔 ID**: DECIDIDO: Claude hace la búsqueda desde el ordenador del usuario con https://commentpicker.com/
  - Funcionamiento: el usuario pasa el perfil desde la app Claude del móvil, Claude consulta commentpicker en el navegador del ordenador y devuelve el ID tal cual sale, sin añadir nada.
  - Requisito: el ordenador conectado (igual que las descargas).
  - A comprobar: posibles verificaciones anti-robot y límites diarios (según su web, TikTok permite 2 búsquedas gratis al día).
  - PRUEBA 11/12/2026 (TikTok ID Finder, cuenta pública «tiktok», navegador integrado de la app Claude):
    - El botón es «Watch ad & get TikTok user ID»: primero intenta mostrar un anuncio. Con las cookies opcionales rechazadas el anuncio no carga («failed to load ad») y la web sigue igualmente.
    - Después aparece una casilla de Cloudflare Turnstile («Verify you are human»). Claude no puede marcarla: hace falta que una persona la pulse en el ordenador.
    - Consecuencia: la búsqueda NO se puede hacer solo desde el móvil. Alguien tiene que pulsar la casilla en el ordenador en cada búsqueda (o al menos cuando Cloudflare la pida).
    - Sin resultado todavía: no se ha llegado a ver el ID ni el límite diario.
    - Si la casilla se pulsa minutos después de que aparezca, la web responde «Verification failed or expired. Please try again.». Hay que pulsarla nada más salir.
  - Falta decidir: qué muestra el botón 🆔 en la página (abrir la app Claude, mantener commentpicker como respaldo, etc.).
- **⬇️ Descargas**: ELEGIDA LA OPCIÓN 3.
  - Descarga con yt-dlp en el ordenador del usuario, que tiene VPN de Países Bajos.
  - INSTALADO 11/12/2026 con winget: yt-dlp 2026.12.06 y FFmpeg 9.1 (necesario para unir vídeo y audio). Aún no se ha probado ninguna descarga.
  - yt-dlp guarda también los datos de la publicación: fecha de subida, cuenta e ID.
  - Funcionamiento: el usuario pasa el enlace desde la app Claude del móvil, Claude lo descarga en el ordenador y deja el vídeo en una carpeta.
  - Requisito: el ordenador conectado a la sesión (app Claude de escritorio → Ajustes → Claude Code → Remote Control → añadir una carpeta).
  - Respaldo en la página: botón a https://es.savefrom.net con el aviso «Activa la VPN antes de entrar».
  - El aviso de la VPN es solo texto. Una web no puede activar la VPN ni elegir el país.
  - Posible mejora: convertir el aviso en un botón que abra la app de VPN del móvil. FALTA saber qué VPN usa el usuario en el ordenador y en el móvil.

## Decisiones abiertas

- HECHO: protegida con el mismo código que la app OSINT y con los enlaces cifrados (datos/datos.json, generado con datos_pub.py).
- Si cambia el código de la app OSINT, hay que volver a generar datos/datos.json.

## 📞 Consulta de teléfonos en archivos propios (PENDIENTE: se retoma con el usuario en su ordenador)

- El usuario dará acceso a archivos de datos de su ordenador.
- Recomendado: que los datos NO salgan del ordenador. La consulta se hace a través de Claude (app del móvil → Claude busca en el ordenador → responde). El botón de la página solo abre la app Claude.
- Alternativa (no recomendada): subir los datos cifrados a la página, como la app OSINT. Quedarían en un repositorio público aunque estén cifrados.
- Falta saber: formato de los archivos (Excel, CSV, PDF…), tamaño aproximado y qué datos tienen.
- El usuario contempla la opción B: acceso solo para un número limitado de personas, con clave.
- Aviso obligatorio dentro de la página, igual que en la app OSINT: «INFORMACIÓN RESERVADA. Uso exclusivo de las personas autorizadas. Prohibido reenviar o difundir su contenido. La revelación de informaciones que deban permanecer reservadas puede constituir delito (art. 417 del Código Penal) y vulnera el deber de secreto profesional (art. 5.5 de la Ley Orgánica 2/1986, de Fuerzas y Cuerpos de Seguridad).»
- Si se elige B: clave larga (frase de 5 o más palabras) y cifrado igual que la app OSINT. Valorar un alojamiento con inicio de sesión real, de modo que los archivos no se puedan descargar sin identificarse.

## Cola automática: pedidos desde la web (12/12/2026)

- «Obtener ID» y «Descargar publicación» ya NO abren Claude. La web deja el pedido cifrado en un repositorio PRIVADO de GitHub (`jmhs-2026/datos-cola`) y el programa vigilante del ordenador lo atiende con yt-dlp.
- Cifrado:
  - pedido: con la clave del ordenador (`datos/pc.json` pública; la privada `pc_privada.pem` está solo en `Documents\OSINT\vigilante`);
  - resultados (`resultados.json`) y vídeos (`medios/*.bin`): con la clave de la app (`data.json`), igual que los enlaces;
  - token de GitHub de la cola: en `datos/token.json`, cifrado con la clave de la app. Lo crea y lo guarda la persona dueña con `python guardar_token.py` (Claude no lo ve).
- Programa vigilante: `Documents\OSINT\vigilante\vigilante.py` (config.json, vigilante.log). Arranca con Windows (acceso directo en la carpeta Inicio, `instalar_arranque.ps1`). Mira la cola cada 30 s.
- La cola se guarda siempre como un único commit (sin historial): como máximo 30 resultados y 20 vídeos (≤ 95 MB cada uno; si pasa, se recomprime). Los anteriores siguen en el ordenador (`Documents\OSINT\Descargas`).
- Solo admite URLs https de redes sociales conocidas (lista DOMINIOS en vigilante.py).
- El usuario autorizó (12/12/2026) que el vigilante suba solo, sin preguntar, los resultados y vídeos cifrados a la cola privada. Los cambios de la web (este repositorio) se siguen subiendo solo con su permiso.
- Sustituye a `herramientas\osint_buscar.py` y `resultados_pub.py` (ya no se usan; `datos/resultados.json` ya no existe).
- Limitaciones: Instagram, Facebook y X pueden pedir sesión iniciada y fallar; el error sale en la tarjeta del resultado. El ordenador tiene que estar encendido.

## Teléfonos: decisión (12/12/2026)

- Claude NO hace consultas de teléfonos en los archivos «FILTRADO FACEBOOK» (formato de la filtración de Facebook de 2021) ni en los bots de Telegram. La fila «Teléfono» solo abre los bots con el número ya puesto (t.me/<bot>?start=<número>) para que el usuario consulte él mismo.
