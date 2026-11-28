"""Parche de Flameshot (3.15), lado del visor: ofrecerlo UNA sola vez (y otra por
cada actualización de Flameshot que lo pierda) y aplicarlo.

El trabajo lo hace /usr/libexec/picphotoviewer/picphotoviewer-flameshot. Compilar
tarda minutos y el visor se cierra con un clic: por eso se aplica en un proceso
aparte (`--parche-flameshot --grafico`), que avisa con notificaciones.
"""
import os
import subprocess
import sys

from core import config
from core.idioma import tr
from core.logger import get_logger

log = get_logger()
AYUDANTE = "/usr/libexec/picphotoviewer/picphotoviewer-flameshot"


def _version():
    return subprocess.run([AYUDANTE, "version"], capture_output=True, text=True, timeout=10).stdout.strip()


def que_preguntar():
    """"" (nada), "nuevo" (nunca se preguntó y no tiene el parche) o "perdido"
    (Flameshot se actualizó y dejó el parche atrás; una vez por cada versión)."""
    if not os.path.isfile("/usr/bin/flameshot") or not os.path.isfile(AYUDANTE):
        return ""
    try:
        estado = subprocess.run([AYUDANTE, "estado"], capture_output=True, timeout=10).returncode
        if estado == 1 and config.get("preguntar_flameshot").lower() in ("si", "sí", "1", "true", "yes"):
            return "nuevo"
        if estado == 2 and config.get("flameshot_preguntado") != _version():
            return "perdido"
    except (OSError, subprocess.SubprocessError):
        pass
    return ""


def marcar_preguntado():
    config.set("preguntar_flameshot", "no")
    try:
        config.set("flameshot_preguntado", _version())
    except (OSError, subprocess.SubprocessError):
        pass


def lanzar():
    """Aplica el parche en un proceso que sobrevive al visor."""
    main = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "main.py")
    subprocess.Popen([sys.executable, "-I", main, "--parche-flameshot", "--grafico"], start_new_session=True,
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def aplicar_grafico(notificar):
    """Devuelve "" si salió bien, o el texto del error."""
    notificar(tr("Parche de Flameshot"), tr("Preparando y compilando; tarda unos minutos."))
    try:
        r = subprocess.run([AYUDANTE, "aplicar"], capture_output=True, text=True, stdin=subprocess.DEVNULL,
                           env=dict(os.environ, PPV_GRAFICO="1"))
        error = "" if r.returncode == 0 else (r.stderr.strip()[-1500:] or tr("el ayudante falló"))
    except OSError as e:
        error = str(e)
    if error:
        log.error("No se pudo aplicar el parche de Flameshot", {"error": error})
        return error
    log.info("Parche de Flameshot aplicado")
    notificar(tr("Parche de Flameshot aplicado"), tr("El botón «abrir con» ya abre PicPhotoViewer."))
    return ""
