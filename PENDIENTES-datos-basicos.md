# Pendiente: página «Datos básicos»

Página sencilla con botones grandes y el icono de OSINT Ceuta (icon-512.png).

## Botones

- **☎️ Teléfono**: dos bots de Telegram. FALTAN los enlaces. Falta decidir si van en dos botones o en uno.
- **🆔 ID**: commentpicker. Probar en el móvil antes de fijarlo:
  - https://commentpicker.com/lookup-tools.php (normal y con «Sitio de escritorio»)
  - https://miniwebtool.com/instagram-user-id-lookup/ (solo Instagram, como alternativa)
- **⬇️ Descargas**: ELEGIDA LA OPCIÓN 3.
  - Descarga con yt-dlp en el ordenador del usuario, que tiene VPN de Países Bajos.
  - yt-dlp guarda también los datos de la publicación: fecha de subida, cuenta e ID.
  - Funcionamiento: el usuario pasa el enlace desde la app Claude del móvil, Claude lo descarga en el ordenador y deja el vídeo en una carpeta.
  - Requisito: el ordenador conectado a la sesión (app Claude de escritorio → Ajustes → Claude Code → Remote Control → añadir una carpeta).
  - Respaldo en la página: botón a https://es.savefrom.net con el aviso «Activa la VPN antes de entrar».

## Decisiones abiertas

- Si la página va protegida con código y los enlaces cifrados, como la app OSINT, o abierta.

## 📞 Consulta de teléfonos en archivos propios (pendiente de decidir)

- El usuario dará acceso a archivos de datos de su ordenador.
- Recomendado: que los datos NO salgan del ordenador. La consulta se hace a través de Claude (app del móvil → Claude busca en el ordenador → responde). El botón de la página solo abre la app Claude.
- Alternativa (no recomendada): subir los datos cifrados a la página, como la app OSINT. Quedarían en un repositorio público aunque estén cifrados.
- Falta saber: formato de los archivos (Excel, CSV, PDF…), tamaño aproximado y qué datos tienen.
