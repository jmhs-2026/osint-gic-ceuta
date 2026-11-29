# Publicación de barridos (uso interno)
Las tareas programadas añaden cada informe cifrado con `python3 osint_pub.py data.json <apartado> informe.json`.
Apartados: inmigracion, amenazas, paloma, ordenpublico. (`novedades` se gestiona desde el «+» de la app.)
Solo se usa la clave pública que figura en data.json; no hay secretos en este repositorio.

## Imágenes de publicaciones de interés
En el informe, cada elemento de `interes` admite `"imagenes": [{"ruta": "/ruta/local.jpg", "pie": "Descripción"}]`.
El script las cifra en `img/<apartado>/` (el repositorio es público: nunca subir imágenes sin cifrar).
Al publicar: `git add data.json img`.
