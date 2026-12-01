#!/usr/bin/python3 -I
"""Prueba de interacción del visor (offscreen): botones, teclado, arrastre,
miniaturas, presentación, papelera y cerrar con clic fuera de la foto.

    python3 -I tools/pruebas/prueba_visor.py

Sin argumentos se corre dos veces, en español y en inglés (PPV_IDIOMA), cada
una en su propio proceso (el idioma se decide una vez por proceso).
"""
import sys, os, tempfile, shutil, subprocess
if len(sys.argv) == 1:
    total = 0
    for lang in ("es", "en"):
        print(f"--- idioma {lang}", flush=True)
        r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__), lang],
                           env=dict(os.environ, PPV_IDIOMA=lang))
        total |= r.returncode
    print("TODO OK" if total == 0 else "HAY FALLAS")
    sys.exit(1 if total else 0)
IDIOMA = sys.argv[1]
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, "src"))
S = tempfile.mkdtemp(prefix="ppv-visor-")
from PIL import Image
os.makedirs(S + "/f2")
os.makedirs(S + "/home")  # sin HOME existente no hay papelera (ni Qt ni gio pueden crearla)
for i in range(1, 13):
    Image.new("RGB", (4000, 3000) if i % 3 == 0 else (1024, 768), (i * 20, 90, 160)).save(f"{S}/f2/{i}.jpg")
# animaciones: 3 cuadros de colores distintos, en bucle
_cuadros = [Image.new("RGB", (320, 240), c) for c in ((255, 0, 0), (0, 255, 0), (0, 0, 255))]
_cuadros[0].save(f"{S}/f2/13.gif", save_all=True, append_images=_cuadros[1:], duration=60, loop=0)
_cuadros[0].save(f"{S}/f2/14.webp", save_all=True, append_images=_cuadros[1:], duration=60, loop=0, lossless=True)
os.environ.update(QT_QPA_PLATFORM="offscreen", HOME=S+"/home", XDG_DATA_HOME=S+"/home/.local/share")
from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest
from PySide6.QtCore import Qt, QEventLoop, QPoint, QPointF, QTimer
from PySide6.QtGui import QWheelEvent
app=QApplication([])
# un aviso modal colgaría la prueba: se registra en vez de mostrarse
from PySide6.QtWidgets import QMessageBox
avisos = []
QMessageBox.warning = staticmethod(lambda *a, **k: avisos.append(a[2] if len(a) > 2 else a))
QMessageBox.critical = QMessageBox.warning
from visor.ventana import Visor
from visor import estrellas
v=Visor(S+'/f2/3.jpg'); v.resize(1600,900); v.show(); v._aparicion=1
res=[]
def ok(n,c): res.append((n,bool(c)))
def esperar(ms=600):
    # OJO: QTest.qWait NO sirve aquí: retiene el GIL y los hilos de carga no
    # avanzan mientras dura (medido: 1 vuelta de un hilo en 600 ms, contra 536
    # con un bucle de eventos). La aplicación real corre en app.exec(), que sí
    # lo suelta.
    bucle = QEventLoop(); QTimer.singleShot(ms, bucle.quit); bucle.exec()
def boton(i):
    v._ubicar_botones(); c=v._por_id[i].rect.center().toPoint()
    QTest.mouseClick(v, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, c)
import time; t0=time.time()
while v.img is None and time.time()-t0<5: esperar(20)
ok("carga", v.img is not None and v.indice==2)
# idioma: los textos visibles salen en el elegido y caben
from core import idioma
from PySide6.QtGui import QFont, QFontMetrics
ok(f"idioma {IDIOMA}", idioma.actual() == IDIOMA)
esperado = {"es": ("Abrir con editor", "Abrir carpeta"), "en": ("Open in editor", "Show in folder")}[IDIOMA]
ok("textos de la barra", (v._por_id["editor"].texto, v._por_id["carpeta"].texto) == esperado)
v._ubicar_botones()
f = QFont(v.font()); f.setPixelSize(12); fm = QFontMetrics(f)
ok("el texto cabe en su botón", all(fm.horizontalAdvance(v._por_id[i].texto) + 12 <= v._por_id[i].rect.width()
                                    for i in ("editor", "carpeta")))
barra = [v._por_id[i].rect for i in ("zoom_mas", "zoom_menos", "zoom_1", "editor", "anterior", "play",
                                     "siguiente", "carpeta", "rot_izq", "rot_der", "estrella", "menu")]
ok("botones sin encimarse", all(a.right() <= b.left() + 0.01 for a, b in zip(barra, barra[1:])))
boton("siguiente"); esperar(); ok("siguiente", os.path.basename(v.ruta)=="4.jpg")
QTest.keyClick(v, Qt.Key.Key_Left); esperar(); ok("flecha izq", os.path.basename(v.ruta)=="3.jpg")
QTest.keyClick(v, Qt.Key.Key_End); esperar(); ok("fin", v.indice==len(v.lista)-1)
QTest.keyClick(v, Qt.Key.Key_Home); esperar(); ok("inicio", v.indice==0)
# animadas (GIF, WebP): los cuadros van pasando; una foto fija no se anima
def colores(ms=700):
    vistos = set(); fin = time.time() + ms / 1000
    while time.time() < fin:
        esperar(15)
        if v.img is not None: vistos.add(v.img.pixelColor(10, 10).name())
    return vistos
ok("foto fija sin animación", v.img is not None and v._pelicula is None)
for nombre in ("13.gif", "14.webp"):
    v.ir_a(v.lista.index(f"{S}/f2/{nombre}")); esperar()
    ok(f"{nombre} se anima", v._pelicula is not None and len(colores()) == 3)
    pantalla = set()
    for _ in range(30):
        esperar(25); pantalla.add(v.grab().toImage().pixelColor(v._rect_foto().center().toPoint()).name())
    ok(f"{nombre} se pinta cuadro a cuadro", len(pantalla) == 3)
v.hide(); ok("oculta: animación en pausa", len(colores(300)) == 1)
v.show(); ok("visible otra vez: sigue", len(colores()) == 3)
# a una foto que NO está en la caché: mientras carga, la animación anterior no debe seguir pintándose
v.cargador.olvidar(f"{S}/f2/7.jpg"); v.ir_a(v.lista.index(f"{S}/f2/7.jpg"))
ok("al salir de la animada se detiene enseguida", v._pelicula is None and v.img is None)
esperar(); ok("y la foto siguiente queda fija", v._pelicula is None and len(colores(300)) == 1)
v.ir_a(v.lista.index(f"{S}/f2/13.gif")); esperar(200)
ok("vuelve desde la caché y se anima", len(colores()) == 3)
v.ir_a(0); esperar()
# foto grande para zoom: buscar una 4000x3000
for i,r in enumerate(v.lista):
    from visor.imagenes import dimensiones
    if dimensiones(r).width()==4000: v.ir_a(i); break
esperar(1200)
z0=v.zoom_actual(); boton("zoom_mas"); esperar(); ok("zoom +", v.zoom_actual()>z0*1.2)
boton("zoom_1"); esperar(); ok("1:1", abs(v.zoom_actual()-1)<1e-6)
c=v._area_foto().center().toPoint()
QTest.mousePress(v, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, c)
QTest.mouseMove(v, c+QPoint(200,100)); QTest.mouseRelease(v, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, c+QPoint(200,100))
ok("arrastre mueve", v.centro.x()>100 and v.isVisible())
QTest.keyClick(v, Qt.Key.Key_0); esperar(); ok("0 = ajustar", v.zoom is None and v.centro==QPointF(0,0))
boton("zoom_menos"); esperar(); ok("no aleja más allá de ajustada", v.zoom is None)
boton("estrella"); ok("estrella", estrellas.tiene_estrella(v.ruta))
boton("estrella"); ok("quitar estrella", not estrellas.tiene_estrella(v.ruta))
# parche de Flameshot: una sola pregunta; con «Sí» se lanza, con «No» no
from core import config, flameshot
lanzados = []; textos = []
flameshot.lanzar = lambda: lanzados.append(1)
_que = flameshot.que_preguntar
motivo = [""]
flameshot.que_preguntar = lambda: motivo[0] if config.get("preguntar_flameshot") == "si" else ""
def _responder(i):
    def f():
        c = QApplication.activeModalWidget(); textos.append(c.text()); c.buttons()[i].click()
    return f
for boton_, esperado, motivo[0] in ((1, 0, "nuevo"), (0, 1, "perdido")):
    config.set("preguntar_flameshot", "si")
    QTimer.singleShot(200, _responder(boton_)); v.preguntar_flameshot()
    ok(f"flameshot: respuesta {boton_}", len(lanzados) == esperado and len(textos) == 2 - boton_)
    v.preguntar_flameshot()  # si preguntara otra vez, esto quedaría colgado
    ok("flameshot: una sola vez", config.get("preguntar_flameshot") == "no")
flameshot.que_preguntar = _que
ok("flameshot: textos distintos", len(set(textos)) == 2)
v.activateWindow(); v.setFocus(); esperar(100)  # el diálogo se llevó el foco
# rotar: gira a la vista (no de golpe) y lo que queda en pantalla es lo del archivo
from PySide6.QtGui import QColor
Image.new("RGB", (900, 300), (200, 0, 0)).save(S + "/g.png")
_g = Image.open(S + "/g.png").convert("RGB"); _g.paste((0, 0, 200), (0, 0, 450, 300)); _g.save(S + "/g.png")  # azul a la izquierda
v.lista.insert(v.indice + 1, S + "/g.png"); v.navegar(+1); esperar()
def pixel(dx, dy):
    c_ = v._area_foto().center().toPoint()
    q = v.grab().toImage().pixelColor(c_ + QPoint(dx, dy)); return "a" if q.blue() > 120 and q.red() < 80 else "r" if q.red() > 120 and q.blue() < 80 else "-"
ok("antes de rotar", pixel(-200, 0) + pixel(200, 0) == "ar")
v.cargador.mini(v.ruta); esperar(200)
for ident, signo, final in (("rot_der", -1, "ar"), ("rot_izq", 1, "ar")):
    boton(ident)
    ok(f"{ident}: no salta", v.img is not None and v._giro is not None and abs(v._giro[0] - signo * 90) < 45)
    t0 = time.time(); angulos = []
    while v._giro is not None and time.time() - t0 < 3:
        esperar(10)
        if v._giro: angulos.append(v._giro[0])
    ok(f"{ident}: pasa por ángulos intermedios hasta 0", len({round(x) for x in angulos}) >= 4
       and all(abs(b) <= abs(a) and b * signo >= 0 for a, b in zip(angulos, angulos[1:])))
    ok(f"{ident}: dura entre 0,15 y 0,8 s", 0.15 < time.time() - t0 < 0.8)
    queda = pixel(0, -200) + pixel(0, 200) if ident == "rot_der" else pixel(-200, 0) + pixel(200, 0)
    ok(f"{ident}: queda bien", queda == final)
    ok(f"{ident}: pantalla = archivo", v.img.convertToFormat(v.img.Format.Format_RGB32) ==
       type(v.img)(v.ruta).convertToFormat(v.img.Format.Format_RGB32))
v.rotar(90); m_ = v.cargador.mini(v.ruta); v._parar_giro()
ok("la miniatura gira", m_ is not None and m_.pixelColor(48, 10).blue() > 120 and m_.pixelColor(48, 86).red() > 120)
v.navegar(-1); v.navegar(+1); esperar(300)
ok("al volver sigue rotada", v.img is not None and (v.img.width(), v.img.height()) == (300, 900))
v.rotar(-90); v._parar_giro()
# a medio giro, lo pintado es la foto vista en ese ángulo: arrancando, igual que antes de rotar
v.rotar(90); v._anim_giro.pause(); v._giro = v._giro_desde
ok("el giro arranca donde estaba", pixel(-200, 0) + pixel(200, 0) + pixel(0, -200) == "ar-")
v._giro = (-45.0, 1.0, QPointF(0, 0))
ok("a 45 grados se pinta inclinada", pixel(-140, -140) + pixel(140, 140) + pixel(0, -200) + pixel(-200, 0) == "ar--")
v._parar_giro()
# clics seguidos: encadena y el archivo queda rotado todas las veces
boton("rot_der"); esperar(60); boton("rot_der")
ok("clics seguidos: se suman los ángulos", v._giro is not None and v._giro[0] < -91)
boton("rot_der"); esperar(900)  # con el de arriba son 4: como al principio
ok("cuatro giros = original", v._giro is None and pixel(-200, 0) + pixel(200, 0) == "ar" and Image.open(v.ruta).getpixel((5, 5)) == (0, 0, 200))
m_ = v.cargador.mini(v.ruta)
from visor.cargador import _mini_cuadrada
ok("miniatura = archivo", m_ is not None and m_.size() == _mini_cuadrada(v.ruta).size()
   and m_.pixelColor(10, 48).blue() > 120 and m_.pixelColor(86, 48).red() > 120)
boton("rot_der"); esperar(60); v.navegar(-1); ok("cambiar de foto corta el giro", v._giro is None); esperar()
from shutil import which
if which("exiftran"):
    v.ir_a(0); esperar(); w_, h_ = v.img.width(), v.img.height(); boton("rot_der"); esperar(600)
    ok("JPEG rotado, pantalla = archivo", (v.img.width(), v.img.height()) == (h_, w_) == Image.open(v.ruta).size)
    boton("zoom_1"); esperar(); boton("rot_izq"); esperar(600)
    ok("rotar con zoom vuelve a ajustada", v.zoom is None and v._giro is None and (v.img.width(), v.img.height()) == (w_, h_))
v.ir_a(4); esperar()
# tooltips: ninguno en los botones; en el carrete, el nombre de la foto
from PySide6.QtWidgets import QToolTip
from visor import ventana as _vent
tips = []
class _Tip:
    showText = staticmethod(lambda p_, t_, *k: tips.append(t_)); hideText = staticmethod(lambda: tips.append(None))
_vent.QToolTip = _Tip
v._ubicar_botones()
from PySide6.QtGui import QMouseEvent
from PySide6.QtCore import QEvent
def pasar(c_):
    c_ = QPointF(c_)
    v.mouseMoveEvent(QMouseEvent(QEvent.Type.MouseMove, c_, v.mapToGlobal(c_), Qt.MouseButton.NoButton,
                                 Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier))
sobre = set()
for b_ in v.botones:
    pasar(QPointF(v.width() - 12, 12) if b_.id == "cerrar" else b_.rect.center()); sobre.add(v._hover)
ok("el puntero pasó por todos los botones", sobre == {("boton", b_.id) for b_ in v.botones})
ok("botones sin tooltip", tips and not any(tips) and v.cursor().shape() == Qt.CursorShape.PointingHandCursor)
tips.clear(); i_, r_ = [x for x in v._posiciones_tira() if x[0] == v.indice + 1][0]; pasar(r_.center())
ok("el carrete sí muestra el nombre", tips == [os.path.basename(v.lista[i_])])
pasar(v._por_id["play"].rect.center()); ok("del carrete a un botón se oculta", tips[-1] is None)
_vent.QToolTip = QToolTip
# clic en tile vecino
v._ubicar_botones(); pos=[r for i,r in v._posiciones_tira() if i==v.indice+1][0].center().toPoint()
idx=v.indice; QTest.mouseClick(v, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, pos); esperar()
ok("clic en miniatura", v.indice==idx+1)
boton("play"); ok("presentación", v.presentando and v._timer_pres.isActive())
QTest.keyClick(v, Qt.Key.Key_Escape); ok("esc sale de presentación", not v.presentando and v.isVisible())
n=len(v.lista); r=v.ruta; QTest.keyClick(v, Qt.Key.Key_Delete); esperar()
ok("papelera", len(v.lista)==n-1 and not os.path.exists(r))
QTest.keyClick(v, Qt.Key.Key_F1); ok("ayuda", v._mostrar_ayuda)
QTest.keyClick(v, Qt.Key.Key_Escape); ok("esc cierra ayuda", not v._mostrar_ayuda and v.isVisible())
QTest.mouseClick(v, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, QPoint(10,300)); esperar(100)
try: cerrada = not v.isVisible()
except RuntimeError: cerrada = True  # WA_DeleteOnClose ya la destruyó
ok("clic fuera cierra", cerrada)
ok("sin avisos de error", not avisos)
for a in avisos: print("AVISO:", a)
for n,c in res: print(("OK   " if c else "FALLA"), n)
print(sum(c for _,c in res), "de", len(res))
shutil.rmtree(S, ignore_errors=True)
sys.exit(0 if all(c for _,c in res) else 1)
