
Hacer un sample_pipeline para explicar los conceptos básicos sin ir paso a paso


# Abstracto

`nk` es un framework para desarrollar pipelines y workflows en `nuke`. El framework consta de dos módulos:
## `mdl`

Este módulo está escrito en python puro sin dependencias de terceros. Es un módulo de utilidades que entre otras cosas permite la recarga de código en tiempo de ejecución agilizando considerablemente el desarrollo con python en nuke.
## `nk`

Este módulo depende de `mdl` y permite simplificar la instalación y definición de plugins, creación de nodos y paneles personalizados y creación de callbacks aprovechando la naturaleza de código interactivo que le brinda `mdl`.

La instalación es relativamente simple, descarga la última release del  [repositorio](https://github.com/javi2d/nuke/releases/tag/nk)  y replica la siguiente estructura en tu carpeta local de nuke.

```
📁 .nuke
	📄 init.py
	📁 mdl
	📁 nk
```

`.nuke/init.py`
```python
import nk
nk.set_devmode( True )
nk.pipeline.easy_setup( 'pipe' )
import pipe
```

Tras importar el modulo `nk` activamos el modo desarrollador con `nk.set_devmode( True )`, esto nos permitirá que el código se recargue de forma automática cuando haya cambios en los archivos ( el funcionamiento de está mecánica lo veremos mas adelante ). 

Con la linea `nk.pipeline.easy_setup( 'pipe' )` auto generamos la estructura de carpetas del módulo dónde vamos a construir nuestro pipeline.

Finalmente, importamos el módulo que la linea anterior acaba de crear. 
# Primer Arranque

Tras arrancar nuke se debería generar la estructura del módulo `pipe`. 

```
📁 pipe
	📁 plugins
		📁 Legacy
		📁 Menus
			📁 Node
			📁 Nuke
	📁 unodes
	📄 __init__.py
```

`📄 ./pipe/__init__.py`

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
	
	if mdl.DEVMODE:
		nk.pipeline.add_dev_tools()
```

El módulo `pipe` consta de 3 bloques fundamentales
- Carga de módulos necesarios

- Función `init` :
	Esta función se evalúa durante la fase `init` y escanea de forma recursiva el contenido de la carpeta `pipe/plugins`, es básicamente un `nuke.pluginAddPath` recursivo.

- Función `menu` : 
	Esta función se evalúa durante la fase `menu`
	 - genera una serie de comandos para ayudar al desarrollo ( en caso que estemos en modo desarrollo )
	 - carga los `plugins` que encuentra dentro de la carpeta `pipe/plugins/menus`
	 - carga los nodos personalizados ( user nodes ) que encuentra dentro de la carpeta `pipe/unodes`  

Los decoradores de ambas funciones permiten controlar ambas fases de inicialización sin tener que dividir el código en dos archivos (`init.py y menu.py`) .

# Plugins y Comandos

Bajo la carpeta `plugins` podemos utilizar los siguientes tipos de archivos:

- Archivos `.png` para utilizar como iconos

- Archivos `.py` que generarán un comando

- Archivos `.gizmo y .nk` los cuales siempre irán acompañados de un archivo `.py` y que generará un comando que nos permitirá crear gizmos y cargar templates.


```
📁 plugins
	📁 legacy
	📁 menus
		📁 Nodes
		📁 Nuke
```

Las carpetas contenidas bajo `plugins/menus` representan uno de los menus o toolbars disponibles en nuke ( el nombre debe ser exacto incluidas mayúsculas ) véase `'Nodes' 'Nuke','Properties','Animation','Viewer' y'Node Graph'`. Desafortunadamente `'Windows' y 'Axis'` no funcionan como deberían  o no he sabido incluir un comando en dichos menus.

Cualquier otro nombre de directorio creará un nuevo toolbar que se puede encontrar bajo el menu `pane/Windows/Custom`.

Esta carpeta se carga con esta línea durante la fase `menu`:

```python
nk.pipeline.load_plugins( './plugins/Menus' )
```

La carpeta `legacy` está para contener los gizmos antiguos que no queremos que se representen en el interfaz como comandos pero que estén disponibles si un script los requiere.

Esta carpeta se incluye en el `pluginPath` con esta línea durante la fase `init` :

```python
nk.pipeline.scan_plugins( './plugins' )
```


Para ilustrar como funciona el mecanismo vamos a crear unos ejemplos. Lo primero de todo arranca nuke y no lo cierres porque tambien vamos a explorar las herramientas de código interactivo.

## Ejemplo1, creacion de un comando simple ( .py )

- Crear un archivo `.py` vacio
- Ejecutar `Nuke/Dev/Reload Pipeline` para recargar los cambios estructurales
- Modificar `params` e `invoke` dentro del 


Crea un archivo `.py` completamente vacio bajo esta carpeta:

```
📁 menus
	📁 Nodes
	📁 Nuke
		📁 Comandos
			📄 comando_simple.py
```

`Nota : Los cambios estructurales, creación, borrado o movimiento de archivos necesitan una recarga explícita del pipeline. No es posible mover gizmos porque una vez que nuke los carga se mantiene el path original y es necesario reiniciar nuke para ver los efectos.`

Una vez que tenemos creado nuestro archivo `comando_simple.py` vamos a ejecutar un comando del menu de desarrollo que va a volver a realizar el mismo proceso que hace nuke al arrancar pero sin volver a arrancarlo. 

























## Archivos .py

Para ejemplificar este concepto replica la siguiente estructura bajo la carpeta `Nuke` , el archivo `my_command.py` debe estar vacio:


📁 Nuke
	📁 Commands
		📄 command.py
```

Si ejecutamos el comando `Nuke/Dev/Reload Pipeline` el sistema rellenará el archivo con un contenido básico

```python
# command.py

import nuke
import mdl
import nk

params = { 
	'label'    : '',
	'shortcut' : '',
}

def invoke():
	pass

```

![[Pasted image 20250923233850.png]]
Al lanzar el comando se ejecuta la funcion invoke definida en el archivo `command.py`.  

Sin recargar ni reiniciar, podemos editar el código de la función y si volvemos a ejecutar el comando en nuke veremos automaticamente el resultado en panel del Script Editor.	

```python
def invoke():
	print( 'Hello World!')
```

Además de poder configurar la ejecucion del comando podemos establecer los argumentos que crean el comando en el interface. Este diccionario puede contener cualquier argumento que admita la función [nuke.Menu.addCommand](https://learn.foundry.com/nuke/developers/latest/pythondevguide/_autosummary/nuke.Menu.html?highlight=addcommand#nuke.Menu.addCommand).

```python
params = { 
	'label'    : 'My Command',
	'shortcut' : 'q',
}
```

Para reflejar estos cambios es necesario ejecutar `Nuke/Dev/Reload Pipeline` lo que creará el nuevo comando, con el nuevo nombre y con el atajo de teclado funcional.

## Archivos .nk y .gizmo

De la misma manera si guardamos un grupo de nodos o un gizmo dentro de la estructura de menus se creará un comando que al ejecutarse creará los nodos correspondientes y tras la creación se ejecutará la funcion `invoke()` del archivo `.py` asociado.

```
📁 plugins
	📁 legacy
	📁 menus
		📁 Nodes
			📁 Gizmos
				📄 my_gizmo.gizmo
				📄 my_gizmo.py
			📁 Toolsets
				📄 my_toolset.nk
				📄 my_toolset.py
		📁 Nuke
```

En caso que se diera esta estructura

```

📁 Nodes
	📁 Combined
		📄 my_tool.nk
		📄 my_tool.gizmo
		📄 my_tool.py

```

Se generarian dos comandos independientes pero que comparten el mismo archivo .py y por lo tanto la ejecucion de invoke

![[Pasted image 20250924071321.png]]

## Creación de comandos de forma programática


Primitivas

```python

cmd.add_command( route , cmd , **kwargs )

cmd.add_separator( route , **kwargs )

cmd.add_menu( route , **kwargs )


Poner ejemplos

nk.cmd.add_command( 'Nuke/*Dev/Reload', lambda: nk.pipeline.reload() , shortcut = 'alt+q' )	
```

Con un context manager

```python

with nk.cmd.menu( route , **kwargs ):
	nk.cmd.add_command( name , cmd , **kwargs )

```


Mediante una funcion decorada

```python
@cmd( route , **kwargs )

@nk.cmd( 'Nodes/Image/GroupLoader')
def group_loader_cmd():
	...
@nk.cmd( 'Nuke/Edit/SearchReplace' , shortcut = 'ctrl+shift+f' )
def search_replace_panel():
	...

@nk.cmd( f'Nuke/Panels/{ucls}')
def create_panel_c():
	...


Revisar este, el formato no está claro

@nk.cmd( f'Nuke/Panels/')
def create_panel_c():

esto mejor
@nk.cmd( f'Nuke/Panels/.')
def create_panel_c():



```


Carga de un directorio

```python
nk.cmd.load_folder( root_folder , menu = '' )
```

Eliminacion de comandos

```python
nk.cmd.remove_command( route , propagate = False )
```

## Tools

Una tool es basicamente un grupo ( o un gizmo derivado de un grupo ) al que le añadimos funcionalidad asociada al archivo .py que acompaña a todos los comandos.

- Creamos un grupo
- Lo exportamos mediante `Properties/Export Tool...`
- Una vez exportado aparecerá en su correspondiente menu y habrá generado su archivo .py de comando
- Añadimos alguno de los siguientes callbacks al archivo `onCreate onDestroy knobChanged updateUI autolabel`
- Exportamos de nuevo la tool ( ya no nos deberia pedir archivo )
- La tool ya tiene la funcionalidad definida por el desarrollador 

```python

```

# Callbacks

Se puede definir un callback decorando una funcion con este decorador

```python
@nk.callback( cbname , *nodeClasses )
def fun():
	...
```

Tambien se puede pasar la funcion de forma explicita al decorador de esta forma

```python
nk.callback( cbname , *nodeClasses )( fun )
```

o mediante la funcion original

```python
nk.callback.add_callback( fun , cbname , *nodeClasses )
```

# User Nodes



```
Notas:

Solo se definen los callbacks necesarios por tipo de nodo, si se define un callback aún no definido es necesario hacer un rebuild al nodo

Para los cambios en la estructura de knobs ocurre lo mismo

Una vez estabilizada la estructura ya no es necesario recargar el nodo ya que el código es interactivo

```



Los user nodes ( unodes ) permiten definir en un solo archivo la definición de knobs y callbacks asociados a una clase concreta de nodo.

Vamos a crear algunos ejemplos para entender los conceptos.

## Ejemplo Grupo Personalizado

Creamos un nuevo archivo bajo la carpeta unodes llamado Group.py

```
📁 pipe
	📁 unodes
		📄 Group.py
```

Pegamos este código y salvamos el archivo

```python
import nuke
import mdl
import nk

'knob structure'
class Knobs:
	press_me = nk.PyScript_Knob( 'press me!' )

'onCreate callback'
def onCreate():
	print( '-> onCreate' , type( nuke.thisNode() )  )

'callback for knob called press_me'
def press_me():
	print( '-> Buton Pressed' )

```

Recargamos el pipeline con el comando `Nuke/Dev/Reload Pipeline`, esto es necesario porque hay un cambio estructural ( nuevo archivo ). 

Una vez recargado, creamos un nodo Group.

![[Pasted image 20250926192141.png]]

Y si presionamos el botón deberiamos tener esto en la salida del script editor

```
-> onCreate <class 'Group'>
-> Buton Pressed
```

Vamos a incluir un nuevo callback en el archivo y lo volvemos a salvar

```python
'autolabel callback'
def autolabel():
	in0 = nuke.thisNode().input(0)
	return in0.name() if in0 else '---'
```

Esta funcion define un callback autolabel para el nodo que muestra el nombre del nodo conectado al input0 del grupo.

Sin embargo aunque cambiemos el input del grupo es necesario mover el timeline para forzar que el autolabel se actualice. Para evitar esto vamos a introducir un nuevo callback.

```python
'inputChange callback'
def inputChange():
	nk.label.update_autolabel()
```

Con este nuevo callback se actualizará el autolabel cada vez que cambiemos el input del nodo sin necesidad de hacer nada mas.

Vamos ahora a añadir algunos knobs a nuestro grupo, el bloque de la clase Knob quedaria tal que asi

```python
class Knobs:
	with nk.Tab( 'My Tool' ):
		press_me = nk.PyScript_Knob( 'press me!' )
		nk.Sep()
		info = nk.String_Knob()
```

La estructura de knobs se genera en `onCreate` por lo que forzando ese callback, ya sea creando un nuevo grupo, cortando y pegando el que ya tenemos, guardando y abriendo de nuevo el script, borrando el nodo y recuperandolo con undo, etc, etc, forzará el callback y actualizará la estructura de knobs.

Otra opcion es utilizar el comando `Nuke/Dev/Rebuild Nodes` 

Para observar el resultado de este cambio es necesario forzar  se pueden hacer varias cosas

- Crear un nuevo grupo, los knobs se construyen en onCreate por lo tanto al crear un nuevo nodo este aparecerá con la nueva definición
- Guardar y volver a abrir el script, los nodos se reconstruiran al 
- Ejecutar ``

!! TODO HACER EJEMPLOS DE COMBINACIONES DE KNOBS

```python

nk.Sep()

nk.Section( label , size = 4 , color = 'Cornsilk' , font = 'Consolas' )

nk.Space_Knob()

nk.Dependency( dep_ucls , start = 0 )
nk.TabBeginGroup_Knob( label = None )
nk.TabEndGroup_Knob( label = None )
nk.Tab( label = None , focus = False )
nk.TabGroup()
nk.KnobGroup( label = None , closed = False )


nk.XXX_Knob( label = None , value = None ,  flags = '' , tooltip = '')



```

# Autolabel

Hablar del manejo de nk.label para construir las cadenas de los autolabel


# Tasks & Taskbars

Como crear un thread  ( con mdl.mp ) asociado a un taskbar , como mostrar los taskbars perdidos

Como hacer un multiprocess con una task






# User Modules

Como definir modulos personalizados para contener código y que sea interactivo





# Testers




# Extra Tools

### nk.node

### nk.script

### nk.select



