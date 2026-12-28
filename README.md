# nk

`nk` es un framework experimental para organizar codigo Python dentro de The Foundry Nuke. Reune utilidades para cargar comandos y plugins, registrar nodos de usuario (unodes), aplicar callbacks y recargar el pipeline durante el desarrollo.

Incluye ademas `mdl`, una capa independiente de utilidades basada en rutas estilo `pathlib`, recarga de modulos y ejecucion auxiliar.

> El proyecto usa APIs internas de Nuke y Python con particularidades propias. Parte de `docs/` conserva notas de versiones anteriores; en caso de discrepancia, prevalecen los modulos Python de la raiz y los ejemplos bajo `tests/`.

## Requisitos

- Foundry Nuke con Python.
- PySide2 o PySide6, segun la version de Nuke.
- Ejecucion dentro del proceso de Nuke; los modulos dependen de `nuke`, `nukescripts` y, en algunos casos, de `hiero.ui`.
- No hay un instalador, `pyproject.toml` ni suite automatizada convencional.

## Instalacion

1. Copia las carpetas `nk` y `mdl` dentro de la carpeta de plugins de Nuke, normalmente `$HOME/.nuke`.
2. Crea un modulo de pipeline propio.
3. Importa ese modulo desde `.nuke/init.py`.

Ejemplo:

```text
$HOME/.nuke/
  init.py
  nk/
  mdl/
  pipeline/
    __init__.py
    events.py
    plugins/
    unodes/
```

`.nuke/init.py`:

```python
import mdl
mdl.set_devmode(True)

import nk
import pipeline
```

`mdl.set_devmode(True)` activa la recarga de modulos. `pipeline/__init__.py` puede seguir el patron usado por los modulos de `tests/`:

```python
import __main__
import mdl
import nk

from . import events

__mod__ = mdl.uberModule()
setattr(__main__, __name__, __mod__)


@nk.startup
def init():
    nk.load_plugins()


@nk.startup
def menu():
    nk.load_toolbars()
    nk.load_unodes()
    nk.load_defaults()
```

Solo se reconocen funciones decoradas con `@nk.startup` cuyo nombre sea `init` o `menu`. Nuke las consume al cargar `startup/init.py` y `startup/menu.py`.

## Inicio del pipeline

Las funciones decoradas se separan en dos fases:

- `init`: carga plugin paths. Habitualmente se usa `nk.load_plugins()`.
- `menu`: construye menús, registra unodes y aplica knob defaults. Habitualmente se usa `nk.load_toolbars()`, `nk.load_unodes()` y `nk.load_defaults()`.

`nk.load_plugins()`, `nk.load_toolbars()` y `nk.load_unodes()` buscan recursos relativos al modulo que las invoca. Los archivos se cargan desde las carpetas `plugins`, `plugins/Toolbars` y `unodes`.

## Comandos

Hay varias formas de registrar comandos.

### Archivos de plugin

Dentro de `plugins/Toolbars` se pueden colocar:

```text
plugins/
  Toolbars/
    Nodes/
      MiHerramienta.cmd.py
      MiHerramienta.gizmo
```

Un `.gizmo`, `.nk` o `.live.nk` se convierte en una entrada de menu. Un `.cmd.py` puede exportar `params` e `invoke()`:

```python
import nuke
import nk

params = {
    "name": "Mi herramienta",
    "shortcut": "ctrl+alt+t",
    "tooltip": "Crea mi nodo personalizado",
}


def invoke():
    nuke.createNode("NoOp")
```

Los parametros admitidos incluyen `name`, `shortcut`, `icon`, `tooltip`, `index`, `readonly`, `shortcutContext`, `tag`, `tagTarget` y `node`.

Tambien se pueden crear comandos directamente:

```python
@nk.cmd("Nuke/File/Clear Script")
def clear_script():
    nk.script.script_clear()
```

El decorador registra la funcion en el menu indicado. Si la ruta termina en `/`, usa el nombre de la funcion como ultima parte de la ruta.

Para carga manual de una carpeta:

```python
nk.cmd.build_commands(
    mdl.shell("./plugins/Toolbars"),
    menu="",
    recursive=True,
)
```

## Unodes

Los unodes son modulos Python que describen knobs y callbacks de una clase Nuke o de una clase de usuario. Se colocan normalmente en `unodes/` y usan este patron:

```python
import nuke
import mdl
import nk

__mod__ = mdl.uberModule()


def onBuild():
    with nk.Tab(__name__):
        nk.PyScript_Knob("press_me", "Press me!")


def onCreate():
    print("Created", nuke.thisNode().fullName())


def knobChanged():
    pass


def press_me():
    print("Pressed")
```

Convenciones relevantes:

- El nombre del archivo identifica la clase registrada, por ejemplo `Stamp.NoOp.py`.
- `onBuild()` declara los knobs.
- `onCreate()`, `knobChanged()` y otros nombres compatibles se pueden usar como callbacks.
- Un nodo creado por `nk.create_unode(ucls, ...)` conserva una referencia a su modulo de usuario.
- `nk.nscript.rebuild_node(node)` reconstruye los knobs de un nodo registrado.

`nk.create_unode()` admite nodos normales, `Panel`, `PanelNode` y parametros de creacion. Consulta `__init__.py` para los detalles exactos.

## Callbacks

Los callbacks se pueden declarar con un decorador:

```python
@nk.callback("onCreate", "Root")
def root_onCreate():
    nk.script.fix_brackets()
```

Tambien se pueden registrar desde codigo:

```python
nk.callback.add_callback(root_onCreate, "onCreate", "Root")
```

Los callbacks mas usados en el repositorio incluyen `onCreate`, `onDestroy`, `knobChanged`, `dropData`, `beforeRender`, `afterRender`, `afterFrameRender`, `onScriptSave` y variantes de render y lifecycle. `callback.py` mantiene el registro global y decide la aplicacion segun la clase de nodo.

## Modulos principales

- `startup.py`: fases `init/menu`, knob defaults y configuracion inicial.
- `cmd.py`: registro de comandos, menus, plugins y shortcuts.
- `nscript.py`: registro y reconstruccion de unodes.
- `callback.py`: registro y ejecucion de callbacks.
- `node.py`: utilidades sobre nodos, paths de lectura/escritura y dependencias.
- `script.py`: operaciones sobre scripts, seleccion, undo, dependencias y exportacion.
- `label.py`: etiquetas HTML y etiquetas temporales.
- `reader.py`: carga y colorizacion de Reader.
- `tool.py`: exportacion, sincronizacion y publicacion de herramientas.
- `dev.py`: herramientas de recarga y depuracion.
- `task.py`: wrapper de `nuke.ProgressTask`.
- `mdl/`: shell de paths, bases de datos locales, multiplataforma y recarga de modulos.

## Desarrollo

El framework activa el modo desarrollador con `mdl.set_devmode(True)`. Los modulos convertidos por `mdl.uberModule()` pasan por una comprobacion de recarga al acceder a sus atributos.

Cuando se activa `nk.dev.activate_devtools()`, se crea el menu `Nuke/DevTools` con operaciones como:

- `Reload Pipeline`
- `Rebuild Selected Node`
- `Show Hidden Knobs`
- `Export Tool`
- `Edit Code`
- `Sync Code`

El menu usa por defecto el shortcut `alt+q` para recargar el pipeline.

## Contenido de `tests/`

`tests/` no es una suite ejecutable de unit tests: contiene modulos y fixtures de integracion pensados para cargarse dentro de Nuke.

- `tests/p0/`: configuracion base, callbacks, unodes y comandos de ejemplo.
- `tests/p1/`: variante de carga y eventos.
- `tests/pd/`: proyecto, render, historia, UI y unodes de desarrollo.
- `tests/ps/`: modulo minimo para pruebas.

Al cargar esta carpeta dentro de Nuke, los archivos `.py`, `.cmd.py`, `.gizmo`, `.nk` y los `global.defaults.txt` permiten validar el comportamiento real de menus, callbacks y nodos.

Ejemplos destacados:

- `tests/p0/unodes/Stamp.NoOp.py`: unode con tabs y callbacks.
- `tests/p0/events.py`: callbacks globales.
- `tests/pd/render.py`: render foreground/background y rangos.
- `tests/pd/project.py`: gestion basica de proyectos y scripts.
- `tests/p0/plugins/Toolbars/Nodes/Tools/`: comandos y gizmos exportados.

## Particularidades y precauciones

- Los modulos se transforman en objetos `UberModule`; no se deben asumir comportamientos normales de importacion Python.
- La resolucion de rutas de `mdl.shell()` puede ser relativa al archivo que llama o al caller si se pasa `delegated=True`.
- Varias APIs esperan estar dentro del proceso principal de Nuke y no funcionan desde un proceso Python aislado.
- Algunos nombres en `docs/` estan obsoletos. Por ejemplo, las notas usan `nk.on_init`, `nk.on_menu`, `nk.load_*` o `nk.cmd.load_commands` en algunos lugares; el codigo actual usa principalmente `@nk.startup`, `@nk.callback`, `@nk.cmd` y funciones de `nk.cmd`.
- Varias funciones estan en desarrollo y contienen ramas comentadas o implementaciones incompletas.
- El comportamiento de recarga es experimental: puede mantener callbacks antiguos o referencias a modulos durante una sesion larga.

## Licencia

MIT. Consulta `LICENSE`.
