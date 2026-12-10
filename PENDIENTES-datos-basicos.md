# Pendiente: página «Datos básicos»

Página sencilla con botones grandes y el icono de OSINT Ceuta (icon-512.png).

## Botones

- **☎️ Teléfono**: HECHO. Dos botones: https://t.me/TrucallerBot?direct y https://t.me/VPNuniversalYourbot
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
