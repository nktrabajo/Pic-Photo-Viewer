# PicPhotoViewer — Contexto del proyecto

Bitácora técnica del proyecto. Se actualiza en **cada sesión de trabajo**: decisiones con
fecha, bugs con causa raíz y la ruta de trabajo con su estado real.

Estándar transversal de ITCorp: `ESTANDAR-ITCorp.md` (copiado en la raíz de este proyecto) —
deploy, logs, migraciones, estructura y plantillas de código. Este archivo no lo repite: solo
anota lo propio de PicPhotoViewer.

> **Proyecto PÚBLICO que no usa el deploy del estándar (2026-11-08, pedido del usuario).**
> Se distribuye SOLO por GitHub (`git@github.com:nktrabajo/Pic-Photo-Viewer.git`) como `.deb`
> en Releases. No hay `update.sh`/`setup.sh`/`rollback.sh`/satélite/APIHub/`version.itc`,
> ni base de datos (`sql/` y `satellite/` del generador se quitaron a propósito). Lo
> equivalente: `VERSION` + `tools/construir_deb.sh` + `tools/publicar_release.sh` (§3.6).

---

## 🔧 EN QUÉ SEGUIR (lista viva, en orden de prioridad)

1. [x] ~~**Probarlo de verdad en el escritorio**~~ — el usuario lo probó en su escritorio
       (2026-11-08): «funciona bien». Para probar un `.deb` de dev:
       `./tools/construir_deb.sh && cp dist/picphotoviewer_*_all.deb /tmp/ && sudo apt install /tmp/picphotoviewer_*_all.deb && nautilus -q`
       **Instalar SIEMPRE desde una copia local**: dentro del montaje SSHFS, root no puede
       leer (montado sin `allow_other`) y apt 3.0 responde un engañoso «Unsupported file
       … given on commandline» (visto 2026-11-08).
2. [x] ~~**Primer push + release `v0.1.0`**~~ — PUBLICADA 2026-11-08 (Claude, con
       autorización explícita del usuario): `main` + tag `v0.1.0` y la release
       https://github.com/nktrabajo/Pic-Photo-Viewer/releases/tag/v0.1.0 con el `.deb` y el
       `.sha256`. Verificado desde afuera: la API devuelve `v0.1.0`, el `.deb` baja y su
       SHA256 coincide, `instalar.sh` responde por raw.githubusercontent. `gh` quedó
       instalado y con sesión de `nktrabajo` en esta máquina.
3. [x] ~~**v0.1.3** (asociación de imágenes, 3.9)~~ — publicada 2026-11-08 con el visto
       bueno del usuario.
4. [x] ~~**v0.2.0**: ícono propio, interfaz en inglés, README en inglés con capturas,
       repositorio APT~~ (3.8, 3.10, 3.11) — pedido 2026-11-08 para promocionar la app.
4b. [x] ~~**v0.2.1**: RAW rápidos (3.13)~~ — publicada 2026-11-08 con el visto bueno del
       usuario; en su equipo quedó instalada la 0.2.1 por apt. Nota de Obsidian:
       `Proyectos/PicPhotoViewer.md`.
4c. [x] ~~**v0.2.2**: GIF y WebP animados (3.14)~~ — publicada 2026-11-21 con el visto bueno
       del usuario. Verificado desde afuera: la API devuelve `v0.2.2`, el `.deb` baja y su
       SHA256 coincide, y el `Packages` de GitHub Pages ya lista la 0.2.2. **El usuario no
       la había probado en pantalla antes de publicar**: falta que la vea con un GIF real.
       Al cierre (2026-11-22) su equipo ya tiene instalada la 0.2.2 (`dpkg -s`) y no reportó
       nada. Cierre de sesión: pruebas completas (120 + 34×2, `lintian`, `desktop-file-validate`,
       `bash -n`) sin fallas; nota de Obsidian al día.
4d. [x] ~~**v0.3.0**: parche opcional de Flameshot (3.15)~~ — publicada 2026-11-28 por Claude, a
       pedido del usuario. Verificado desde afuera: API, `.deb` + SHA256. **El usuario no lo
       había probado en su sesión antes de publicar.**
4e. [x] ~~**v0.3.1**: el visor ofrece el parche de Flameshot (3.16)~~ — publicada 2026-11-28 con el
       visto bueno del usuario. Verificado desde afuera: API, `.deb` + SHA256. El usuario lo
       probó en su sesión el 2026-11-28: «ya funciona» (sin detalle de qué partes).
4f. [x] ~~**v0.3.2**: animación al rotar (3.17)~~ — publicada 2026-11-30 con el visto bueno
       del usuario («todo bien»). Verificado desde afuera: API, `.deb` + SHA256 y `Packages` de
       GitHub Pages; su equipo ya la tiene (`dpkg-query`). Cierre de sesión 2026-11-30: pruebas
       completas (136 + 60×2, `lintian`, `desktop-file-validate`, `bash -n`) sin fallas; nota de
       Obsidian al día (le faltaban la 0.3.0 y la 0.3.1).
4g. [x] ~~**v0.3.3**: sin tooltips en los botones (3.18)~~ — publicada 2026-11-30 a pedido del usuario
       («lo subes de inmediato a github para actualizar y probarlo»). La probó después, el mismo día: «ya funciona». Verificada desde
       afuera: API, `.deb` + SHA256 y `Packages`.
5. [ ] **Promoción** (lo hace el usuario; plan conversado 2026-11-08): alta en AlternativeTo como alternativa a Picasa Photo Viewer; post con el GIF
       en r/linux, r/debian, r/gnome; escribir a It's FOSS / OMG! Ubuntu / Linuxiac.
       Antes de anunciar en Ubuntu, probarlo en una VM (¿trae PySide6 en sus repos?).
6. [x] ~~**Respaldar la clave de firma del repositorio APT** (3.11)~~ — hecho por el usuario
       2026-11-08 (copia cifrada `picphotoviewer-clave-apt.tar.gz.gpg`). Social preview nueva
       subida también (verificado por GraphQL: `usesCustomOpenGraphImage: true`).
7. [ ] Lo de «Qué le falta al proyecto», por prioridad del usuario.

**Parados a propósito, no arrancar sin retomarlos con el usuario**: —

**Decidido que NO se hace**:
- Fondo de **pantalla de bloqueo** propio (2026-11-08): GNOME 48 no lo tiene; la de bloqueo
  muestra el fondo del escritorio difuminado. El usuario eligió cambiar el de **GDM**. Se
  descartó la extensión de GNOME Shell (habría que mantenerla con cada versión de GNOME).
- Actualización **automática** sin preguntar (2026-11-08, pedido del usuario): solo avisa y
  pregunta.
- `.env` del estándar (2026-11-08): es una app de escritorio por usuario, sin secretos →
  `~/.config/picphotoviewer/config.ini` (XDG).

## Qué es esto

Un clon para Linux del **visor de fotos de Picasa**: al abrir una imagen, aparece a pantalla
completa sobre una capa oscura translúcida que deja ver el escritorio, con el nombre y las
dimensiones debajo, la tira de fotos de la carpeta y la barra de botones al pie (`+ − 1:1`,
editor, ◀ ▶ ▶, carpeta, rotar, estrella, menú ▼). Clic fuera de la foto la cierra.

Además pone una foto como **fondo de escritorio en una, varias o todas las pantallas** (con
un diagrama de los monitores reales) y como **fondo de la pantalla de inicio de sesión**,
desde el visor o con clic derecho en Nautilus.

## Objetivo

1. Misma interfaz y comportamiento que el visor de Picasa (captura de referencia del usuario,
   2026-11-08), funcionando en Linux.
2. Instalable con un `.deb` que se registra como visor de imágenes.
3. Menú contextual: fondo de escritorio (por pantalla) y fondo de inicio de sesión.
4. Aviso de versión nueva desde GitHub, con la opción de actualizar.

## Stack (decidido 2026-11-08)

- **Python 3 + PySide6 (QWidgets)** — PySide6 está en los repos de Debian 13
  (`python3-pyside6.*` 6.8.2), así que el `.deb` solo depende de paquetes de `apt`, sin pip.
  QWidgets y no QML (el estándar §10 habla de QML): todo el visor es UNA superficie pintada
  con QPainter con zonas de clic propias; así la translucidez y el estilo «Picasa» no
  dependen del tema del sistema.
- **PIL** (`python3-pil`): EXIF en Propiedades, rotar formatos no-JPEG, JPEG para GDM.
- **exiftran**: rotación de JPEG sin pérdida (ver 3.4).
- **glib** (`gresource`, `glib-compile-resources`) + **pkexec/polkit** para el fondo de GDM.
- **nautilus-python 4.0** para el menú contextual.
- Destino: Debian 13 / GNOME 48. Lo relevado en dev: GNOME Shell 48.7 en **X11**, 4
  monitores (2 verticales), Nautilus 48.3.

## Topología

- **dev**: este árbol (moonserver por SSHFS). Las pruebas corren en local, sin pantalla
  (`QT_QPA_PLATFORM=offscreen`).
- **distribución**: GitHub `nktrabajo/Pic-Photo-Viewer` → Releases con
  `picphotoviewer_X.Y.Z_all.deb` + `.sha256`.
- **equipo del usuario final**: el visor consulta
  `https://api.github.com/repos/nktrabajo/Pic-Photo-Viewer/releases/latest` como mucho una
  vez cada 24 h (3 s después de abrir una foto); si hay versión mayor, pregunta; si acepta,
  baja el `.deb`, verifica el SHA256 y lo instala con `pkexec` + `apt`.

Instalado queda así:

| Ruta | Qué |
|---|---|
| `/usr/bin/picphotoviewer` | lanzador (`python3 -I …/src/main.py`) |
| `/usr/share/picphotoviewer/{src,VERSION}` | el código |
| `/usr/libexec/picphotoviewer/picphotoviewer-gdm` | ayudante root del fondo de GDM |
| `/usr/libexec/picphotoviewer/picphotoviewer-instalar` | ayudante root de actualización |
| `/usr/share/polkit-1/actions/com.itcorp.picphotoviewer.policy` | las 2 acciones de pkexec |
| `/usr/share/nautilus-python/extensions/picphotoviewer-nautilus.py` | menú contextual |
| `/var/lib/picphotoviewer/` | fondo de GDM + copia del tema original |
| `~/.config/picphotoviewer/config.ini` | preferencias del usuario |
| `~/.local/share/picphotoviewer/{fondos/,fondos.json}` | fondos compuestos y su estado |

## Decisiones de diseño

### 3.1 Un fondo por pantalla en GNOME = una imagen «spanned» (2026-11-08, relevado)

GNOME tiene **una sola** imagen de fondo. Con `picture-options='spanned'` mutter la estira
al rectángulo que encierra todas las pantallas (`meta-background.c`, caso SPANNED). Entonces
`src/fondos/aplicar.py` compone una imagen del tamaño de ese rectángulo (en dev 6000×1920),
pinta la foto en las pantallas elegidas y conserva las demás, y la aplica en `picture-uri`
**y** `picture-uri-dark` (sin la segunda, en modo oscuro no cambia nada).

Cómo se conserva lo que había en las pantallas NO elegidas, en este orden:
1. Si el fondo actual es nuestro compuesto y el lienzo no cambió → se copian sus píxeles.
2. Si no, se repinta desde `fondos.json` (pasa al cambiar la disposición de monitores).
3. Si tampoco, se pinta el fondo actual de GNOME con su modo (incluido uno «spanned» ajeno y
   el primer `<file>` de un fondo XML).

Con **una sola pantalla** no se compone: se pone la foto directa con el modo de GNOME. Las
fotos se copian a `~/.local/share/picphotoviewer/fondos/` para que el fondo no dependa de
que el original siga existiendo; lo que ya no se usa se borra (solo de esa carpeta). Cada
compuesto lleva nombre nuevo (con el mismo nombre GNOME no recarga — ver bug 9.a).

### 3.2 Fondo de GDM parcheando el tema de gnome-shell (2026-11-08, pedido del usuario)

Debian 13 NO tiene `alternative` para el tema de GDM (relevado: `update-alternatives
--display gdm-theme.gresource` → no existe). GDM pinta su fondo con `#lockDialogGroup` de
`/usr/share/gnome-shell/gnome-shell-theme.gresource`. El ayudante
`packaging/helper/picphotoviewer-gdm` (root, vía pkexec):

- guarda el original en `/var/lib/picphotoviewer/gnome-shell-theme.gresource.original`
  ANTES del primer parche;
- extrae los 8 recursos, agrega un bloque marcado `/* PicPhotoViewer:inicio … fin */` al
  final de las 3 hojas CSS (dark, light, high-contrast), recompila al lado, **verifica**
  (misma lista de recursos + bloque presente) y recién ahí hace `rename()`;
- `reaplicar` es idempotente (parte siempre de la copia original).

**Regla que no se puede equivocar**: gnome-shell pisa ese archivo al actualizarse. El
paquete tiene un **trigger de dpkg** (`packaging/debian/triggers`) sobre esa ruta → el
`postinst triggered` corre `reaplicar`, que parchea **el tema nuevo** (nunca reinstala un
tema viejo sobre un gnome-shell nuevo). El `prerm remove` restaura el original.

### 3.3 Interfaz (2026-11-08)

`src/visor/ventana.py`: un QWidget sin marco, a pantalla completa en el monitor donde está
el puntero, `WA_TranslucentBackground`, opacidad del fondo configurable (`opacidad_fondo`,
0,72). Disposición copiada de la captura del usuario; los íconos se dibujan en
`src/visor/dibujo.py` — **ningún recurso gráfico de Google**. «Edit in Picasa» y «Upload»
se reemplazaron por **«Abrir con editor»** y **«Abrir carpeta»** (decidido con el usuario).
Las fotos chicas no se agrandan, y no se puede alejar más allá de «ajustada», como en Picasa.
La carga va en hilos (`cargador.py`, QImage nunca QPixmap fuera de la UI) y para zoom < 1
se pinta desde una copia reducida cacheada.

### 3.4 Rotar el archivo, no la vista (2026-11-08)

JPEG con `exiftran -i -p -9/-2`: sin pérdida **y** corrige la orientación EXIF (con
`jpegtran` solo, una foto con orientación ≠ 1 quedaría rotada dos veces). Otros formatos con
PIL conservando el formato (WEBP sin pérdida si el original lo era). No se usó la rotación
«virtual» de Picasa en `.picasa.ini`: los demás programas de Linux no la verían.

### 3.5 Estrellas en `.picasa.ini` (2026-11-08)

`[foto.jpg]` + `star=yes`, como Picasa. Se toca solo esa clave y se conserva el resto del
archivo (caras, rotaciones, álbumes); claves con mayúsculas intactas (`optionxform=str`);
lee UTF-8 o latin-1 (Picasa en Windows escribía ANSI).

### 3.6 Versiones y actualización por GitHub (2026-11-08, pedido del usuario)

- `VERSION` (semver) es la fuente de verdad; `packaging/debian/changelog` debe tener la
  entrada de esa versión (lo exige `publicar_release.sh`).
- `tools/construir_deb.sh` arma el paquete **copiando solo lo que nombra** (no excluyendo):
  la doc interna y las pruebas no pueden colarse.
- Release = tag `vX.Y.Z` + `picphotoviewer_X.Y.Z_all.deb` + `.deb.sha256`. **Sin `.sha256`
  el visor ignora la release**; si el hash no coincide, no instala.
- `picphotoviewer-instalar` (root) solo instala paquetes llamados `picphotoviewer`, copiados
  antes a un directorio de root, con `apt-get install` (resuelve dependencias nuevas).
- Menú ▼ → «Buscar actualizaciones» fuerza la consulta; «No avisar de esta versión» la
  silencia hasta la siguiente.

### 3.8 Ícono de la aplicación (v0.1.2 → propio desde la v0.2.0, 2026-11-08)

**v0.1.2–0.1.3**: el usuario aportó un `icon.png` casi idéntico al logo de Picasa (marca de
Google); se le avisó y lo usó igual. **v0.2.0**: para promocionar la app pidió un ícono
propio; se le mostraron 3 propuestas (fotos apiladas / el propio visor / lente con
estrella) y eligió **«el propio visor» con el pingüino de Linux dentro del paisaje**.

`tools/dibujar_icono.py` lo dibuja con PIL a 4x (sin recursos externos) y escribe
`assets/picphotoviewer.png` (1024×1024) y `assets/vista-previa-social.png` (1280×640).
`construir_deb.sh` genera de ahí un PNG por tamaño del tema hicolor (16…512). El pingüino
está dibujado con formas propias «al estilo de Tux», no es el dibujo de Larry Ewing. Se
borraron `assets/icono-original.png` y `tools/preparar_icono.py` (quedan en la historia).
A 16 px se lee como «foto con tira»; el pingüino se distingue desde 32 px.

Descripción y 14 temas del repo puestos con `gh repo edit` (2026-11-08). La «Social
preview» **no se puede subir por la API**: la sube el usuario en Settings → General.

### 3.9 Asociar las imágenes al visor (2026-11-08, pedido del usuario — v0.1.3)

La asociación es **por usuario** (`~/.config/mimeapps.list`): el `.deb` corre como root y
no puede hacerla. Por eso, en dos lugares:
- `instalar.sh` (corre como el usuario) pregunta al final por `/dev/tty` y llama a
  `picphotoviewer --predeterminado`. Sin terminal, **no** asocia.
- El visor pregunta 0,7 s después de abrir (`Visor.preguntar_predeterminado`) si no es el
  predeterminado: «Sí» / «Ahora no» (repite a los 7 días) / «No volver a preguntar»
  (`config: preguntar_predeterminado=no`). El aviso de actualización espera a que no haya
  otra pregunta abierta, para no encimarlas.
- `desinstalar.sh` borra las líneas `…=picphotoviewer.desktop` de `mimeapps.list`.

**Medido**: con `xdg-mime` y GIO en un entorno aislado, la asociación sí cambia lo que usa
Nautilus. **Bug encontrado al medir** (9.d): si `~/.config` no existe, `xdg-mime` falla a
medias.

### 3.10 Idiomas (2026-11-08, pedido del usuario)

Interfaz en **español e inglés**, según el idioma del sistema. **Sin Qt Linguist ni
gettext/.mo** (decidido con el usuario): nada que compilar.

- `src/core/idioma.py`: `tr(texto_es, **campos)`. El texto fuente es el **español tal
  cual** en el código; el diccionario `EN` da el inglés (145 entradas al 2026-11-30). Variables con
  `{campo}` y `.format()` **después** de traducir — nunca f-strings dentro de `tr()`. Los
  textos definidos a nivel de módulo (atajos de F1, nombres EXIF, modos de ajuste) se marcan
  con `N("…")` y se traducen al usarlos con `tr(variable)`.
- Qué idioma: config `idioma` = `auto` (default) | `es` | `en` (también `PPV_IDIOMA`). En
  `auto`: `LANGUAGE` (su primer elemento), `LC_ALL`, `LC_MESSAGES`, `LANG`; la primera con
  valor decide: «es…» → español, cualquier otra → inglés. Se decide una vez por proceso.
- Sin traducción, o con una traducción que rompe el `.format()`, se muestra el español:
  **nunca rompe**.
- **Los logs NO se traducen** (quedan en español a propósito). Ojo: el texto de una
  excepción que se muestra al usuario sí se traduce, así que el contexto `error` de algunas
  líneas de log puede salir en inglés.
- Los botones estándar de Qt («Close», «OK», el diálogo de imprimir) se traducen cargando
  `qtbase_es.qm` de `qt6-translations-l10n` si está instalado (`main._traducir_qt`); si
  no, quedan en inglés.
- Las píldoras con texto de la barra («Abrir con editor», «Abrir carpeta») y las columnas
  de la ayuda F1 **se miden** con el texto real: el ancho de antes es el mínimo.
- `packaging/nautilus/…`: corre dentro de Nautilus con otro `sys.path` → **no importa
  `core`**; tiene su propio `EN` de 3 textos y repite la regla (lee `config.ini` a mano).
- `.desktop`: inglés por defecto + `[es]` (Name, GenericName, Comment, Keywords).
- No se traducen: los nombres de las opciones de línea de comandos (`--fondo`…, son
  interfaz estable), los textos internos de `argparse` («usage:», «show this help…», de
  Python), los mensajes del ayudante root `picphotoviewer-gdm` (llegan como stderr) y
  los errores de Qt al leer una imagen (`QImageReader.errorString`, en inglés).
- **Probado** (`prueba_todo.py`, bloque «idiomas»): escaneo estático con `ast` de `src/` y
  del plugin — cada `tr("…")`/`N("…")` tiene entrada en su `EN`, mismos `{campos}` en los
  dos idiomas, los kwargs de `tr()` coinciden con los campos, ningún f-string, y `EN` sin
  entradas huérfanas; la elección con 13 combinaciones de entorno + config + `PPV_IDIOMA`;
  el fallback; el plugin cargado con un `gi` falso en los dos idiomas; `desktop-file-validate`.
  `prueba_visor.py` corre entero dos veces (es y en).

### 3.11 Repositorio APT en GitHub Pages (2026-11-08, pedido del usuario — v0.2.0)

Muchos usuarios de Debian desconfían de `curl | bash`; con un repositorio, las versiones
llegan con `apt upgrade`. `tools/publicar_apt.sh` (lo llama `publicar_release.sh` ANTES
de crear la release) clona la rama **`gh-pages`**, copia el `.deb` a
`pool/main/p/picphotoviewer/` (conserva las 3 últimas versiones), genera `Packages` con
`apt-ftparchive` y `Release`, y firma `InRelease` + `Release.gpg`. Se sirve en
`https://nktrabajo.github.io/Pic-Photo-Viewer/` (Pages activado por la API la 1ª vez).

- **Suite `stable`, componente `main`.** El paquete es `all`, pero apt pide
  `binary-<arquitectura>`: el mismo `Packages` va en `binary-{all,amd64,arm64,armhf,i386}`
  (sin eso cada `apt update` avisa).
- **El `.deb` trae el repositorio** (como Chrome o VS Code):
  `/etc/apt/sources.list.d/picphotoviewer.sources` (conffile, deb822 con `Signed-By`) y
  `/usr/share/keyrings/picphotoviewer-archive-keyring.gpg`. Así quien instaló el `.deb` a
  mano o con `instalar.sh` también actualiza por apt; `apt purge` se lleva las dos cosas.
  Lintian da **error `package-installs-apt-sources`**: es regla del archivo oficial de
  Debian, no aplica a un repo de terceros. Aceptado.
- **Clave de firma**: ed25519 sin contraseña (para firmar sin intervención), huella
  `633EF5A6FC400D9514F8C6E1D1B8273177CD5791`, en
  `~/.local/share/picphotoviewer-apt-firma/` (GNUPGHOME propio, FUERA del repo; el
  certificado de revocación está en `openpgp-revocs.d/`). La pública va en
  `packaging/apt/`. **Si se pierde**, los equipos dejan de recibir actualizaciones por apt
  hasta reinstalar un `.deb` con la clave nueva → respaldarla (EN QUÉ SEGUIR 6).
- **Probado** (2026-11-08) con apt aislado (`APT_CONFIG` propio, sin root) contra el sitio
  servido en local: `apt-get update` lo valida con `sqv`, `apt-cache policy` ve la versión
  y `apt-get download` la baja; con el `InRelease` manipulado, apt lo rechaza («Message has
  been manipulated … is not signed»).

### 3.12 README en inglés y capturas (2026-11-08, v0.2.0)

`README.md` en inglés (público principal) y `README.es.md` en español, enlazados entre sí.
Capturas en `assets/capturas/` (visor, ayuda, diagrama de 4 pantallas, `demo.gif` ~3 MB),
generadas sin pantalla con `tools/capturas_readme.py FOTOS FONDO SALIDA [en|es]`: compone
el visor sobre un escritorio falso (fondo Adwaita de GNOME + barra superior dibujada) con
HOME temporal. Las fotos son de Unsplash vía `picsum.photos/id/<n>/1600/1067` (licencia
Unsplash, sin atribución obligatoria; igual se acredita) y NO están en el repo: ids usados
1015 1016 1018 1019 1022 1036 1039 1043 1044 1050 110 129 15 28 29 49.

### 3.13 RAW: el JPEG incrustado en vez de revelar (2026-11-08, reporte del usuario — v0.2.1)

**Síntoma** (captura del usuario): en una carpeta con 1057 CR3 de 28 MB (Canon, en un
SSD NTFS) la tira se llenaba de a una miniatura por segundo. **Medido**: el plugin
`kimg_raw` (LibRaw) tarda **2,2 s por CR3**, y se usaba igual para una miniatura de 96 px
(`setScaledSize` no le ahorra el revelado); el disco lee los 28 MB en 0,12 s, no era eso.

**Arreglo**: `src/visor/raw.py` busca los JPEG que la cámara guarda dentro del RAW (CR3
por cajas ISO BMFF; CR2/NEF/ARW/DNG/… por IFD de TIFF; RAF por su cabecera), elige el
más chico que cubra lo pedido (miniatura → PRVW de 1620×1080) o el más grande para la
vista completa (en CR3, el JPEG de tamaño completo de la 1.ª pista), y aplica la
orientación del RAW. `imagenes.cargar` lo usa para todo RAW; si no hay JPEG usable, o
para la vista completa el más grande no llega al 90 % del tamaño real, sigue con LibRaw.
**Medido con las fotos del usuario**: miniatura 7 ms (1029 en 14 s, un hilo), foto
completa 0,31 s (antes 2,2 s), y en el visor la foto aparece en 0,8 s (antes 5,3 s) con
las 28 miniaturas visibles en 1,4 s.

- La vista completa de un RAW muestra el **JPEG de la cámara**, no un revelado de LibRaw
  (es lo que vio el fotógrafo; se ve más claro que el revelado neutro de antes). Los
  ajustes de los `.xmp` (darktable/Lightroom) no se aplican — tampoco se aplicaban antes.
- **Rotar un RAW** ahora da un aviso claro («rótala en tu revelador») en vez del error
  críptico de PIL. El archivo nunca se tocaba; ahora hay prueba de que queda intacto.
- **Probado** (`prueba_todo.py`, bloque «RAW»): CR3, TIFF y RAF sintéticos con JPEG de
  colores distintos (dicen de cuál salió la imagen) y un JPEG sin pérdida falso (SOF3)
  más grande que los demás; orientación 6 y 8; RAW roto. Sabotajes vistos fallar: sin
  orientación (3 fallas), miniatura del JPEG más grande (2), no usar raw.py (1).
  Aceptar el SOF3 ya no rompe nada porque si un JPEG no decodifica se prueba el siguiente.

### 3.14 Imágenes animadas con QMovie (2026-11-21, pedido del usuario — v0.2.2)

El visor mostraba los GIF como imagen fija. Ahora, si la foto actual tiene más de un cuadro,
`Visor._iniciar_animacion` crea un `QMovie` y **cada cuadro pasa a ser `self.img`**: por eso
zoom, arrastre, copiar e imprimir siguen igual, sin un camino aparte para las animadas.

- Vale para lo que `QMovie.supportedFormats()` da en Debian 13: **gif, webp**, avif(s), jxl,
  mng, ani. **APNG no** (el lector de PNG de Qt no anima) — queda fijo.
- **Tiempos y repeticiones los del archivo** (medido): Qt sube a 100 ms los retardos de
  0–10 ms, como los navegadores; un GIF sin bucle se reproduce una vez y queda en el último
  cuadro.
- Saber si es animada lee el archivo (`imagenes.es_animada`, contar cuadros): lo hace **el
  hilo de carga**, y viaja en la señal (`Cargador.es_animada(ruta)` solo vale para lo que
  está en la caché). `QMovie` en cambio decodifica en el hilo de la interfaz: medido con
  `assets/capturas/demo.gif` (960×540), 6,6 ms por cuadro contando la reducción suave.
- La animación **se detiene al cambiar de foto** (antes de que llegue la siguiente, si no
  el GIF viejo seguiría pintándose bajo el título nuevo) y **se pausa con la ventana
  minimizada**. Solo se repinta el rectángulo de la foto.
- En la presentación un GIF corre los segundos que dura cada foto. Rotar una animada sigue
  dando el aviso de siempre. La miniatura de la tira es el primer cuadro.
- **Probado** (`prueba_visor.py`, +10 comprobaciones por idioma): GIF y WebP de 3 cuadros de
  colores — pasan los 3 por `self.img` **y** por lo que se pinta (`grab()`); una foto fija
  no crea `QMovie`; oculta se pausa y al volver sigue; al ir a una foto fuera de la caché
  se detiene enseguida; al volver desde la caché arranca. Sabotajes vistos fallar: no
  arrancar (5 fallas), no arrancar desde la caché (6), no detener al cambiar (1 — al
  principio no se detectaba y se agregó el caso), no pausar (1).

### 3.15 Parche de Flameshot (2026-11-28, pedido del usuario — v0.3.0, PUBLICADA 2026-11-28)

El botón «abrir con» de Flameshot 12.1 siempre muestra su ventana de aplicaciones; no mira el
visor predeterminado ni tiene opción. `packaging/flameshot/abrir-con-picphotoviewer.patch`
cambia `AppLauncher::pressed()`: guarda la captura en `/tmp` y abre `picphotoviewer`; si no
está o falla, sigue con la ventana original.

- `packaging/helper/picphotoviewer-flameshot aplicar|quitar|estado` corre **como el usuario**:
  baja la fuente de Debian de la misma versión con un apt propio (sin `deb-src` en el sistema,
  firma del índice validada), `sudo apt-get build-dep --no-remove`, parcha, compila con
  `debian/rules build` y quita con `dpkg --purge` **solo** los paquetes que agregó.
- El paquete `flameshot` no se toca: copia en `~/.local/share/picphotoviewer/flameshot/`,
  lanzador `~/.local/bin/flameshot` (gana por PATH) y servicio D-Bus de usuario. No pisa un
  lanzador ajeno. Si cambia la versión del paquete, el lanzador usa el original solo; hay que
  volver a aplicar.
- `instalar.sh` pregunta (por defecto **No**) solo si Flameshot está por apt, es Debian y no
  está ya aplicado. También `picphotoviewer --parche-flameshot` / `--quitar-parche-flameshot`.
  `desinstalar.sh` lo quita. El `.deb` no pregunta: corre como root y esto es por usuario.
- **Diagnóstico equivocado, corregido**: primero se creyó que el botón usaba
  `showOpenWithMenu` (`openwithprogram.cpp`); nadie la llama. Es `AppLauncher::widget()`.
- **Probado** (contenedor Debian 13 con Xvfb, `.deb` instalado con apt): original → sale la
  ventana y el visor no se llama; parchado → 0 ventanas, visor llamado con un PNG y
  `flameshot gui` termina; con otra versión → vuelve al original; tras compilar (2 min, 124
  paquetes temporales) la lista de paquetes queda idéntica; `dpkg -V flameshot` limpio. La
  pregunta de `instalar.sh` con una terminal simulada y ayudante falso (7 casos). 7
  comprobaciones nuevas en `prueba_todo.py`, vistas fallar (`nuestro()` sin mirar la marca).
- **NO verificado**: en la sesión real del usuario, Wayland, Flameshot 13 (Qt6), Ubuntu (se
  rechaza a propósito), `instalar.sh` entero contra una release, servicio D-Bus de usuario en
  una sesión real. El demonio ya abierto (bandeja) usa el original hasta cerrarlo.

### 3.16 El visor ofrece el parche de Flameshot (2026-11-28, pedido del usuario — v0.3.1, PUBLICADA 2026-11-28)

`src/core/flameshot.py` + `Visor.preguntar_flameshot` (1,5 s después de abrir, sin encimarse
con las otras preguntas). **Una sola vez** si Flameshot no tiene el parche
(`preguntar_flameshot`), y **una vez por cada versión** si tenía el parche y una actualización lo
dejó atrás (`flameshot_preguntado` = versión). Quien dijo que no y nunca lo tuvo no vuelve a
verla. La respuesta se marca ANTES de mostrar el diálogo. Contestar en `instalar.sh` también cuenta.

- Con «Sí» se lanza `--parche-flameshot --grafico` en un proceso aparte (el visor se cierra con
  un clic y compilar tarda minutos): avisa con notificaciones, y con un diálogo si falla.
- **Una sola contraseña**: `picphotoviewer-flameshot-deps` (root; pkexec con acción propia, o
  sudo desde la terminal) instala, escribe LISTO y espera a que se cierre su entrada para
  desinstalar lo que agregó. Si quien lo llamó muere, limpia igual. Solo acepta un `.dsc` de
  `flameshot`, copiado antes a un directorio de root.
- **Probado** (contenedor): contraseña cancelada, SIGKILL tras instalar los 124 paquetes (la lista
  vuelve a quedar idéntica), `.dsc` ajeno rechazado, flujo gráfico completo y botón de Flameshot;
  parche de otra versión → pregunta y se reaplica. Sabotajes de `core/flameshot.py` vistos fallar (3).
- **NO verificado**: el pkexec/polkit REAL (en el contenedor era uno falso con sudo), las
  notificaciones y el diálogo en la sesión del usuario, una actualización real de Flameshot.

### 3.17 Animación al rotar (2026-11-30, pedido del usuario — v0.3.2, PUBLICADA 2026-11-30)

Botones ↺ ↻ y Ctrl+R: la foto gira en 300 ms (`DURACION_GIRO`, InOutQuad) y a la vez pasa del
tamaño ajustado viejo al nuevo. Clics seguidos: parte del ángulo en que va y se suman.

- El archivo se escribe igual que antes (síncrono, y primero: si falla no hay giro). Lo que se
  ve se gira **en memoria** (`QImage.transformed`, también la miniatura y la caché,
  `Cargador.girar`) **sin releer el archivo**: sin «Cargando…» de por medio, y con clics
  seguidos una lectura vieja no puede pisar la imagen. Las animadas siguen releyendo.
- Zoom, cambiar de foto o la presentación cortan el giro.
- **Medido** (JPEG 6000×4000, offscreen 1920×1080, disco local): 0,12 s hasta arrancar, 19
  cuadros. Un PNG grande tarda lo que tarde PIL en escribirlo antes de empezar a girar (igual
  que antes tardaba en cambiar).
- **Probado**: +21 comprobaciones por idioma en `prueba_visor.py`. Sabotajes vistos fallar: no
  animar (7), sentido contrario (6), no inclinar al pintar (2), no encadenar (1), miniatura sin
  girar (1; al principio no se detectaba y se agregó el caso), caché sin actualizar (4).
- El usuario dio el visto bueno («todo bien») antes de publicar, sin detalle de qué probó.

### 3.18 Sin tooltips en los botones (2026-11-30, pedido del usuario — v0.3.3, PUBLICADA 2026-11-30)

Molestaban al pasar el mouse. Solo el carrete muestra tooltip (el nombre de la foto). Se quitó el
campo `Boton.ayuda` y sus 14 traducciones; los atajos siguen en la ayuda (F1 o «?»).
**Probado**: 4 comprobaciones por idioma pasando el puntero por los 14 botones y el carrete;
volviendo a poner un tooltip en los botones, fallan.

### 3.7 Logs (2026-11-08)

`~/Logs/PicPhotoViewer-<fecha>.txt` como el estándar, pero solo se registran **acciones**
(fondo, rotación, papelera, actualización) y errores: abrir y cerrar una foto no deja
archivo. Como un visor se abre muchas veces al día, se conservan los últimos 50.

## Estructura actual (2026-11-08)

```
VERSION                         versión del paquete (semver)
README.md / README.es.md        el del repo público, en inglés / en español
LICENSE                         MIT
instalar.sh                     instalador de una línea desde la última release
desinstalar.sh                  apt purge + rescata el fondo actual + pregunta por los datos
src/main.py                     entrada: visor, --fondo, --fondo-gdm, --restaurar-gdm, --version
src/core/flameshot.py           ofrecer y lanzar el parche de Flameshot (3.16)
src/core/                       logger (estándar), config (XDG, no .env) e idioma (es/en, 3.10)
src/visor/ventana.py            la ventana estilo Picasa (≈900 líneas)
src/visor/dibujo.py             botones e íconos pintados
src/visor/cargador.py           imágenes y miniaturas en hilos, caché LRU
src/visor/imagenes.py           formatos, orden natural, carga con EXIF
src/visor/raw.py                JPEG incrustados en los RAW (3.13)
src/visor/acciones.py           rotar, papelera, editor, carpeta, visor predeterminado
src/visor/estrellas.py          .picasa.ini
src/visor/dialogos.py           propiedades (EXIF), atajos, acerca de
src/fondos/componer.py          pantallas y composición del lienzo (puro, probado píxel a píxel)
src/fondos/aplicar.py           orquesta el fondo por pantalla + fondos.json
src/fondos/gnome.py             gsettings
src/fondos/dialogo.py           diagrama de pantallas
src/fondos/gdm.py               lado usuario del fondo de GDM
src/actualizar/github.py        consulta, descarga y verificación de releases
src/actualizar/ui.py            el aviso «¿actualizar?»
packaging/helper/               los 3 ayudantes root (gdm, instalar, flameshot-deps) y el de Flameshot (como usuario, 3.15)
packaging/flameshot/            el parche de Flameshot (3.15)
packaging/debian/               control.in, postinst, prerm, postrm, triggers, changelog, copyright
packaging/polkit/               acciones de pkexec
packaging/nautilus/             extensión del menú contextual
packaging/picphotoviewer.desktop
assets/picphotoviewer.png       ícono 1024×1024 (tools/dibujar_icono.py)
assets/capturas/                capturas y GIF del README (tools/capturas_readme.py)
assets/vista-previa-social.png  1280×640 para la vista previa social de GitHub
tools/construir_deb.sh          arma dist/*.deb + .sha256
tools/publicar_release.sh       tag + push + gh release (LO CORRE EL USUARIO)
tools/check_system.sh           diagnóstico solo lectura
tools/dibujar_icono.py          dibuja el ícono y la vista previa social
tools/capturas_readme.py        capturas del README sin pantalla
tools/publicar_apt.sh           repositorio APT firmado en gh-pages (3.11)
packaging/apt/                  .sources, clave pública e index.html del repositorio APT
tools/pruebas/                  prueba_todo.py (136) y prueba_visor.py (64 × 2 idiomas)
```

## Cómo se verificó (2026-11-08)

- **`tools/pruebas/prueba_todo.py` — 136 comprobaciones, 0 fallas** (53 en la v0.1.0; +11 de la asociación en la v0.1.3; +45 de idiomas, 3.10; +11 de RAW, 3.13; +16 de Flameshot, 3.15 y 3.16): orden y
  formatos; `.picasa.ini` (conserva claves de Picasa, borra secciones vacías, sin permiso
  falla); composición píxel por píxel con **la disposición real de los 4 monitores de dev**
  (rellenar, ajustar, centrar, extendida sobre 2 pantallas); `aplicar()` con gsettings falso
  (1ª vez conserva el fondo de fábrica, 2ª conserva la 1ª, cambio de disposición, una sola
  pantalla); rotación PNG; GitHub contra un `http.server` local (versión nueva, prerelease,
  sin `.sha256`, **SHA256 distinto rechazado**, una consulta por día); ayudante de GDM sobre
  una **copia** del tema real: los 8 recursos, CSS con el bloque y el resto byte a byte
  igual, reaplicar no duplica, trigger tras «actualizar gnome-shell», rechaza no-JPEG,
  restaurar deja el archivo **idéntico al de fábrica** (`cmp`).
- **`tools/pruebas/prueba_visor.py` — 64 comprobaciones × 2 idiomas (es y en), 0 fallas**
  (24 hasta la v0.2.1; +10 de animadas, 3.14; +21 del giro, 3.17; +4 de tooltips, 3.18): clics en botones, teclado, arrastre, zoom (no aleja más allá de ajustada), estrella,
  clic en miniatura, presentación y Esc, Supr a la papelera, ayuda, clic fuera cierra; y
  por idioma: el elegido, los textos de la barra, que el texto quepa en su botón y que los
  botones no se encimen.
- **Vistas fallar a propósito** (en una copia del código): rellenar↔ajustar (2 fallas), no
  borrar sección vacía (1), no verificar SHA (1), GDM sin bloque CSS (5), no copiar
  «previo» (2 — antes no se detectaba y se agregó el caso que esconde la foto original),
  clic fuera no cierra + zoom sin límite (2); idiomas (3.10): quitar una entrada de `EN`
  (2), `{campo}` distinto en la traducción (antes rompía con KeyError → se agregó el
  fallback), f-string dentro de `tr()` (2), texto del plugin sin traducir (3), regla de
  `LANGUAGE` mal (1).
- **Capturas offscreen** del visor (normal, 200 %, ayuda) sobre un escritorio falso, y del
  diagrama de pantallas con los 4 monitores de dev (normal y extendida): se ven como la
  captura de referencia. Idiomas (3.10): visor, barra, ayuda F1, menú ▼, diagrama de
  pantallas, Propiedades, «visor predeterminado» y Acerca de, en inglés y en español:
  nada se corta.
- **`.deb`**: `lintian` limpio salvo `no-manual-page`; `desktop-file-validate` OK; la
  extensión de Nautilus cargada con el `gi` real (`Nautilus 4.0`) devuelve los 3 ítems con
  1 imagen y ninguno con 2; el paquete extraído arranca (`--version` → 0.1.0).

**Lo que NO se pudo verificar**, y queda para el usuario:

> **2026-11-08**: el usuario lo instaló desde GitHub, lo probó en su escritorio y dijo que
> «funciona bien» (sin detalle de qué partes). La lista de abajo es lo que Claude no pudo
> ver; no se volvió a revisar punto por punto.

- **Nada se vio en una pantalla real**: translucidez sobre el escritorio con mutter,
  pantalla completa en el monitor del puntero, animaciones, menú ▼, impresión.
- **El fondo «spanned» en GNOME de verdad** (no se cambió el fondo del usuario). La
  alineación depende de que el lienzo de Qt (`virtualGeometry`) coincida con el de mutter;
  en X11 sí debería. **Wayland con escalas distintas por monitor: sin probar.**
- **GDM real**: no se corrió nada como root ni se cerró sesión. Falta ver que el fondo
  aparece y que el trigger corre en una actualización real de gnome-shell.
- **Instalar el `.deb`** con `apt` (dependencias reales, postinst, polkit) y la
  actualización completa desde una release (no hay release todavía).
- **Rotación de JPEG**: `exiftran` no está instalado en dev; la prueba se salta (lo instala
  la dependencia del `.deb`).
- Copiar con `xclip` (no está instalado en dev; va como Recommends).

### Cómo correr las pruebas

```bash
cd ~/Documents/moonserverSSHFS/Proyectos/PicPhotoViewer
python3 -I tools/pruebas/prueba_todo.py && python3 -I tools/pruebas/prueba_visor.py
./tools/construir_deb.sh && lintian --tag-display-limit 0 dist/*.deb
```

## Cómo se libera

1. Subir `VERSION` y agregar la entrada en `packaging/debian/changelog`.
2. Commit.
3. `./tools/publicar_release.sh` (el usuario, o Claude con su visto bueno explícito): corre
   las pruebas, arma el `.deb`, actualiza el repositorio APT (`publicar_apt.sh`, necesita la
   clave de 3.11), crea el tag, hace push y la release con los 2 adjuntos.

Qué NO viaja en el `.deb`: `CLAUDE.md`, `ESTANDAR-ITCorp.md`, `doc/`, `tools/`, `README.md`
(el paquete copia solo lo que nombra `construir_deb.sh`). En el **repo público** está todo
menos `ESTANDAR-ITCorp.md` (D1).

**Instalar desde GitHub** (lo que se le da a cualquiera): `instalar.sh` en la raíz baja la
última release, verifica el SHA256 e instala desde un temporal local:

```bash
curl -fsSL https://raw.githubusercontent.com/nktrabajo/Pic-Photo-Viewer/main/instalar.sh | bash
curl -fsSL https://raw.githubusercontent.com/nktrabajo/Pic-Photo-Viewer/main/desinstalar.sh | bash
```

`desinstalar.sh` (pedido del usuario, 2026-11-08): `apt purge` (el prerm devuelve el tema
de GDM original, el postrm borra `/var/lib/picphotoviewer`); **si el fondo de escritorio
actual es un compuesto nuestro, lo copia a `~/.local/share/backgrounds/` y apunta GNOME
ahí** — si no, al borrar los datos el escritorio quedaría gris; pregunta por `/dev/tty` si
borrar preferencias/fondos/caché (`--todo` sin preguntar); no toca los `.picasa.ini`.
Probado en seco con HOME, gsettings y dpkg falsos.

## Ruta de trabajo

1. [x] 2026-11-08 — Proyecto creado con `nuevo-proyecto.sh`; quitados `sql/` y `satellite/`.
2. [x] 2026-11-08 — Visor completo, fondos por pantalla, GDM, Nautilus, actualizador,
       `.deb`, pruebas.
3. [x] 2026-11-08 — Prueba real en el escritorio del usuario: funciona bien.
4. [x] 2026-11-08 — D1 y D2 resueltos; releases v0.1.0 a v0.1.3.
5. [x] 2026-11-08 — v0.2.0: ícono propio, inglés, README con capturas, repositorio APT.
6. [x] 2026-11-08 — v0.2.1: RAW rápidos con el JPEG incrustado.
11. [x] 2026-11-30 — v0.3.3: sin tooltips en los botones (3.18), publicada.
10. [x] 2026-11-30 — v0.3.2: animación al rotar (3.17), publicada.
9. [x] 2026-11-28 — v0.3.1: el visor ofrece el parche (3.16), publicada.
8. [x] 2026-11-28 — v0.3.0: parche de Flameshot (3.15), publicada.
7. [x] 2026-11-21 — v0.2.2: GIF y WebP animados, publicada.

## Bugs encontrados y corregidos

### 9.a Dos fondos aplicados en el mismo segundo pisaban el mismo archivo (2026-11-08)

- **Síntoma**: la prueba «compuesto viejo borrado» falló.
- **Causa raíz**: el nombre era `compuesto-<fecha hasta segundos>-<pid>.jpg`; dos
  aplicaciones en el mismo segundo y proceso generaban el mismo nombre. GNOME no recarga
  una imagen cuyo URI no cambió, así que en uso real el segundo fondo no se vería.
- **Arreglo**: `src/fondos/aplicar.py` — se agregan los nanosegundos al nombre.
- **Verificado**: la prueba pasa; falló antes del arreglo.

### 9.b Al cerrar con miniaturas en cola, errores «Internal C++ object already deleted» (2026-11-08)

- **Causa raíz**: las tareas del QThreadPool seguían corriendo después de que Qt destruyó el
  `_Puente` por el que devuelven el resultado.
- **Arreglo**: `src/visor/cargador.py` `_Tarea.run` ignora ese `RuntimeError`.

### 9.c Diagnóstico equivocado sobre la papelera (2026-11-08, corregido en la misma sesión)

`prueba_visor.py` falló en «papelera» con `gio: … No such file or directory`. **Se creyó**
que `QFile.moveToTrash` devolvía `False` habiendo movido el archivo, y se cambió
`acciones.py` en consecuencia. **Era falso**: la prueba usaba un `HOME` que no existía, así
que ni Qt ni gio podían crear la papelera; el «No such file» era la carpeta de la papelera,
no la foto. Se revirtió el cambio en `acciones.py` y se creó el `HOME` en la prueba.

### 9.d La asociación de imágenes quedaba a medias sin `~/.config` (2026-11-08)

- **Síntoma** (en la prueba aislada, antes de publicar): `xdg-mime default` dio
  `touch: cannot touch …/mimeapps.list` y el archivo quedó con una línea suelta.
- **Causa raíz**: `xdg-mime` no crea la carpeta de configuración.
- **Arreglo**: `src/visor/acciones.py` `hacer_predeterminado` la crea antes.
- **Verificado**: la prueba arranca SIN la carpeta; sacando el `makedirs` fallan 3
  comprobaciones.

### 9.e La ventana se congelaba leyendo JPEG de un QBuffer en los hilos (2026-11-08, antes de publicar)

- **Síntoma**: con la primera versión de `raw.py`, el visor sobre la carpeta real dejó de
  pintarse más de 25 s (faulthandler: 4 hilos en `QImageReader.read`, el principal en
  `paintEvent`). Sin `raw.py` la ventana respondía.
- **Causa raíz**: el `QBuffer` creado desde Python es un envoltorio de PySide; cada
  lectura virtual que hace `QImageReader` sobre él toma el GIL, y con 4 hilos leyendo
  así el hilo de la interfaz no lo conseguía.
- **Arreglo**: `raw.py` analiza los marcadores del JPEG a mano (tamaño, SOF, EXIF) y
  decodifica con `QImage.fromData`; nada de QBuffer/QIODevice creados en Python dentro
  de los hilos de carga. Comentario «OJO» en el código.
- **Verificado**: misma medición, la ventana pinta cada 0,5 s y la foto llega en 0,8 s.

### 9.f La prueba del visor esperaba con `QTest.qWait`, que no deja correr los hilos (2026-11-21)

- **Síntoma**: al agregar las animadas, «foto fija» y «zoom +» fallaban a veces: la foto
  pedida seguía «pendiente» 600 ms después y llegaba justo con el siguiente evento de teclado.
- **Causa raíz**: `QTest.qWait` retiene el GIL de Python mientras espera, y los hilos de
  carga lo necesitan. Medido: un hilo dio 1 vuelta en 600 ms de `qWait` y 536 con un
  `QEventLoop`. **No es un bug del visor** (corre en `app.exec()`, que sí suelta el GIL); la
  prueba no lo notaba porque solo miraba fotos que ya estaban en la caché.
- **Arreglo**: `prueba_visor.py` `esperar()` usa `QEventLoop` + `QTimer`; ya no queda ningún
  `qWait`. Comentario «OJO» en la prueba.
- **Verificado**: 3 corridas seguidas, 34 de 34 en los dos idiomas.

## Caminos descartados por experimento (no por opinión)

- `update-alternatives` para el tema de GDM → en Debian 13 no existe esa alternativa → por
  eso se parchea el gresource (3.2).

## Qué le falta al proyecto (relevado el 2026-11-08)

- APNG: se muestra fijo (Qt no lo anima). No hay pausa ni avance cuadro a cuadro en las
  animadas (3.14).
- RAW: no se aplican los ajustes de los `.xmp`; la vista completa es el JPEG de la cámara (3.13).
- Si cambian los monitores (enchufar/desenchufar), el fondo compuesto no se rearma solo;
  se rearma al aplicar el siguiente.
- Fondo XML de GNOME (los que cambian con la hora): al componer se toma su primera imagen.
- Página de manual (`lintian: no-manual-page`).
- Wayland sin probar (la translucidez y `screenAt` pueden comportarse distinto).

## Seguridad

Sin servidor ni nada expuesto; lo sensible son los **tres ayudantes que corren como root**:
- `picphotoviewer-gdm`: solo acepta un JPEG regular (no enlace) ≤ 40 MB; escribe solo en
  `/var/lib/picphotoviewer/` y el gresource; `#!/usr/bin/python3 -I`; `PPV_RAIZ` solo sirve
  para las pruebas (pkexec limpia el entorno).
- `picphotoviewer-instalar`: solo instala un `.deb` cuyo `Package` es `picphotoviewer`,
  copiado antes a un directorio de root. polkit pide contraseña de administrador en las dos
  (`auth_admin_keep` / `auth_admin`).
- `picphotoviewer-flameshot-deps`: solo instala las dependencias de un `.dsc` de `flameshot` con
  paquetes de los repositorios del equipo y quita lo que agregó; polkit `auth_admin`.
- El actualizador no instala nada sin verificar el SHA256 publicado. Riesgo aceptado: el
  `.sha256` vive en la misma release que el `.deb` (protege contra descargas corruptas, no
  contra una cuenta de GitHub comprometida). Firmar con GPG queda como mejora.

No hay `SEGURIDAD.md` todavía: no hay superficie web.

## Reglas de trabajo (contrato con Claude)

Las del estándar (§2), adaptadas a que este proyecto no tiene servidor ni base de datos:

- Claude deja los cambios **listos en dev** (código + pruebas + `.deb` armado + doc) y avisa
  **qué falta publicar y con qué comando**.
- Claude **no** corre `publicar_release.sh`, no hace `git push`, no crea tags ni releases, y
  no hace commit sin pedido explícito.
- Claude **no** corre los ayudantes como root ni instala el `.deb` en la máquina del
  usuario: el GDM se prueba sobre una COPIA del tema (`PPV_RAIZ`).
- Claude **no** cambia el fondo real del usuario en las pruebas (gsettings falso).
- Se dice explícitamente qué quedó **sin verificar**.

## Decisiones abiertas

- [x] 2026-11-08 — **D1 — Doc interna en el repo público** — resuelto (usuario):
      `ESTANDAR-ITCorp.md` **fuera del repo** (en `.gitignore`, vive solo en dev porque
      describe la infraestructura interna de ITCorp); `CLAUDE.md` sí se publica. Como el
      commit inicial del generador ya lo tenía y no se había publicado nada, se rehízo el
      commit raíz sin él (no quedó en la historia).
- [x] 2026-11-08 — **D2 — Licencia** — resuelto (usuario): **MIT** (`LICENSE`, y
      `License: Expat` en `packaging/debian/copyright`).
- [x] 2026-11-08 — **Fondo de bloqueo** — resuelto: fondo de GDM (3.2).
- [x] 2026-11-08 — **Botones en lugar de «Edit in Picasa» / «Upload»** — resuelto: «Abrir
      con editor» y «Abrir carpeta».
- [x] 2026-11-08 — **Deploy** — resuelto: solo GitHub Releases, sin autoactualización;
      aviso + pregunta (3.6).
