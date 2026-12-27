# Publicación de barridos (uso interno)
Las tareas programadas añaden cada informe cifrado con `python3 osint_pub.py data.json <apartado> informe.json`.
Apartados activos: inmigracion, amenazas, paloma, marruecos, deportaciones, perfiles. (`novedades` se gestiona desde el «+» de la app.)
Solo se usa la clave pública que figura en data.json; no hay secretos en este repositorio.

## Imágenes de publicaciones de interés
En el informe, cada elemento de `interes` admite `"imagenes": [{"ruta": "/ruta/local.jpg", "pie": "Descripción"}]`.
El script las cifra en `img/<apartado>/` (el repositorio es público: nunca subir imágenes sin cifrar).
Al publicar: `git add data.json img`.

## Seguimientos cesados (Histórico)
Al cesar un seguimiento: renombrar `sections.<apartado>` a `hist_<apartado>` en data.json, quitarlo de `SECCIONES` y añadirlo a `HIST` en index.html (nombre y fecha de cese), dar de baja su tarea programada. Se muestra en el apartado «HISTÓRICO · Seguimientos cesados», siempre tras Informe-novedad.
En el Histórico cada seguimiento cesado es una carpeta que se abre y se ve igual que cuando estaba activo (último informe + «Informes anteriores»).

## Aviso de nueva versión (cierre y reentrada)
Cuando un cambio de la app (no de los barridos) exija que los usuarios cierren y vuelvan a entrar: subir a la vez `APPV` en index.html y `v` en version.json (mismo número nuevo) y poner en `motivo` la razón (p. ej. NUEVOS SEGUIMIENTOS ACTIVOS). A quien tenga la app abierta le sale el aviso «ATENCIÓN POR CAMBIOS EN LA APP, SE REQUIERE QUE CIERRE Y VUELVA A ACCEDER PARA ACTUALIZACIÓN (motivo)» con botón «Actualizar ahora». Subir también la versión `V` de sw.js. Los barridos nuevos NO necesitan aviso (la app se refresca sola).
El aviso también es obligatorio al cesar un seguimiento y pasarlo a la carpeta del Histórico (motivo: SEGUIMIENTO CESADO ARCHIVADO EN HISTÓRICO).

## Informe Word de cada barrido (plantilla permanente, desde 08/12/2026)
Tras publicar en la app, cada barrido genera su informe Word con `osint_informe_docx.py` (misma carpeta del repositorio):
`python3 osint_informe_docx.py /home/claude/informe.json /home/claude/INFORME_<APARTADO>_<DDMM_HHMM>.docx --apartado "<Apartado>" [--previo otro.json]`
Usa el mismo informe.json que se publica (las imágenes con "ruta" local). Claves opcionales: `valoracion` ([{"titulo","texto"}], bloque 6) y `periodo` (texto). El Word no se sube a ningún sitio: se entrega a Jose con SendUserFile. Requiere `pip install --break-system-packages python-docx pillow`.
