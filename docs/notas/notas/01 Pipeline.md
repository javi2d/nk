
# Pipeline


**`📄 .nuke/pipe/__init__.py`**

```python

import nuke
import mdl
import nk

@nk.on_init
def init():
    nk.pipeline.scan_plugins( './plugins' )

@nk.on_menu
def menu():
	nk.pipeline.load_plugins( './plugins/Menus' )
	nk.pipeline.load_nodes( './unodes' )

```
- Los decoradores `@nk.on_init` y `@nk.on_menu` permiten ejecutar las funciones decoradas en la etapa correspondiente de la carga de nuke. Este patrón nos permite tener definido el código en un solo archivo en lugar de dos diferentes.

- Durante la etapa `init`:
	- Escaneamos los plugins ( `.gizmo y .png` ) contenidos en la carpeta `./pipe/plugins`. Basicamente es un `nuke.pluginAddPath` recursivo.

- Durante la etapa `menu`:
	- Procesamos los plugins de la subcarpeta `./pipe/plugins/Menus`. Este proceso convertirá cada elemento encontrado en un comando como veremos un poco mas adelante.
	- Procesamos los `unodes' ( user nodes ) que encontremos dentro de la carpeta `./pipe/unodes`


> [!NOTE] Nota
> Cuando veas un path relativo como los de este código, piensa siempre en la carpeta del archivo donde se evalua. El path resultante será relativo a esa carpeta. En este caso `./plugins` -> `$USER/.nuke/pipe/plugins`.

> [!NOTE] Nota
> La barra `/` es válida incluso en windows. No es necesario que definas tus paths con dobles `\\`.

Es el momento de arrancar nuke. Tras la inicialización se crearán de forma automática la estructura de carpetas que hemos definido en ambas etapas.

```
📁 pipe
	📄 __init__.py
	📁 plugins
		📁 Legacy
		📁 Menus
			📁 Nodes
			📁 Nuke
	📁 unodes
```

Además de eso debería aparecer un menu de comandos de desarrollo en la barra de menús de nuke.

![[Pasted image 20250905070834.png]]

> [!NOTE] Nota
> En general el código va a ser interactivo, no es necesario recargar nada para que el código se actualice automáticamente, simplemente salvar. Sin embargo con los cambios estructurales ( crear archivos nuevos, moverlos de sitio, etc ) y con las actualizaciones de knobs y callbacks de los unodes es mucho mas práctico hacer una recarga completa del programa para obtener el resultado correcto.  

Se recomienda trabajar con un layout similar a este:

![[Pasted image 20250905065254.png]]
