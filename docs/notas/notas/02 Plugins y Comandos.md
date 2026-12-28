___

<< [[01 Pipeline]]                                         [[03 unodes y callbacks]] >>

# En resumen, plugins y comandos  

Las diferentes formas de crear un comando

- Un fichero .cmd.py dentro de la carpeta plugins
- Carga manual del contenido de una carpeta arbitraria
	- `nk.cmd.load_commands( mdl.shell( './dev' ) , menu = 'Nuke' )`
- Decorando una funcion con 
	- `@nk.cmd( 'Nuke/MyCmdMenu/MyCmd' )`
- Añadiendo un comando individual con
	- `nk.cmd.add_command( 'Nuke/File/Clear', lambda: nk.script.script_clear() )`

# En detalle, plugins y comandos

La estructura de carpetas dentro de `./pipe/plugins` nos permitirá de forma semiautomatica:

- Cargar archivos `.gizmo` e iconos `.png`
- Cargar toolsets `.nk`
- Cargar comandos `.cmd.py`

Primero vamos a ver como funciona este subsistema y como se refleja el contenido de estas carpetas en el interfaz de nuke.

## Gizmos

1. Crea un grupo en nuke y expórtalo como gizmo.

![[Pasted image 20250905071155.png]]

La estructura debería quedar tal que así, debes crear las carpetas intermedias:

```
📁 plugins
	📁 Menus
		📁 Nodes
			📁 Gizmos
				📄 MyGizmo.gizmo
```

2. Ejecuta el comando `*Dev/Reload Pipeline` o utiliza el shortcut `alt+q`.

![[Pasted image 20250905070834.png]]

3. Observa como aparece un nuevo comando en la barra de herramientas `Nodes` de nuke bajo un submenu llamado . Si lo ejecutas verás que crea el gizmo que acabamos de crear en el DAG.

 ![[Pasted image 20250905072102.png]]  ![[Pasted image 20250905071701.png]]

4. Junto al `.gizmo` se habrá creado un archivo de comando `MyGizmo.cmd.py` que nos permitirá configurar los parámetros y la lógica del comando. Mas adelante profundizaremos más es este tipo de archivos.

```
📁..
	📁 Nodes
		📁 Gizmos
			📄 MyGizmo.cmd.py
			📄 MyGizmo.gizmo
```

> [!NOTE] Nota
> Los archivos `.cmd.py` son los que en ultima instancia generan el comando en nuke. Estos archivos y su contenido se generan de forma automática cuando es necesario, por ejemplo en caso que el archivo no exista o que el archivo esté vacio.
 
## Toolsets

Podemos aplicar el mismo principio que con los gizmos para archivos `.nk` lo que equivaldría al sistema de `toolsets` de nuke.

1. Crea un conjunto de nodos que quieras guardar, por ejemplo esto:
![[Pasted image 20250905113416.png]]

2. Exporta los nodos con `File/Export Comp Nodes...`
![[Pasted image 20250905114023.png]]

Recarga con `*Dev/Reload Pipeline` y ya deberias tener tu nuevo comando disponible que importará los nodos que acabamos de exportar

```
📁..
	📁 Nodes
		📁 Tools	
			📄 Blur_x3.cmd.py
			📄 Blur_x3.nk
```


![[Pasted image 20250905124545.png]]


## Archivos de Comandos

Continuamos con la misma lógica pero esta vez no vamos a crear ni un `.gizmo` ni un `.nk`, esta vez vamos a crear directamente un archivo `.cmd.py`

```
📁..
	📁 Nodes
		📁 Cmds	
			📄 MyCommand.cmd.py
```

Al ejecutar `Nuke/*Dev/Reload Pipeline` el comando aparecerá y como estaba vacio el sistema lo rellenará con una plantilla de código predefinida.

📄 MyCommand.cmd.py
```python
import nuke
import mdl
import nk
import pipe

params = { 
	
	'name'     : '',
	'shortcut' : '',
	'tooltip'  : '',

}

def invoke():
	pass
```

Observamos tres bloques en el archivo:

- `imports` de los módulos que necesitemos 
- `params {}` que básicamente son los argumentos ( con matices ) que internamente se pasarán a `nuke.addCommand` cuando se crea el comando.
- `invoke ()` que se evalúa cada vez que se ejecuta el comando desde nuke.

### imports




### params

Tenemos disponibles los siguientes parámetros para utilizar en este diccionario:

==`shortcut,icon,tooltip,index,readonly,shortcutContext,tag,tagTarget,node`==

Para mas información sobre estos puedes consultar la [documentacion de nuke.Menu.addCommand](https://learn.foundry.com/nuke/developers/latest/pythondevguide/_autosummary/nuke.Menu.html?highlight=addcommand#nuke.Menu.addCommand)

Un par de detalles sobre estos parametros:

- Si no se define `name` se establece el nombre completo del archivo.
- `command` no es definible ya que el comando es la función `invoke()`
- `shortcutContext` viene predefinido con valor 2 ( DAG )

Si editamos para obtener esto:

📄 MyCommand.cmd.py
```python
params = { 
	
	'name'     : 'My Command',
	'shortcut' : 'ctrl+q',
	'icon'  : 'Group.png',

}

def invoke():
	print( 'Hello World!' )

```

```
📁 Nodes
	📁 Cmds	
			📄 MyCommand.cmd.py
```




### invoke

Que decir de invoke?

Que cuando el comando crea nodos estos quedan seleccionados

Tirar de funciones de módulos? Asi es mas facil de buscar, almacenar, dividir y complementar con funciones similares

Mantener clean and tidy

Manipular los menus colindantes o el propio comando ( menu item )

## Creacion de comandos de forma programatica

Las dos formas de carga de carpetas

nk.cmd.load_commands( './plugins/Menus' )
nk.cmd.load_commands('./dev' , menu = 'Nuke' )

Es equivalente a que dev estuviera en ./plugins/Menus/Nuke/dev



Como decorador, cuidado en que etapa se evalua. Recuerda que los modulos en los que se va a definir se cargan durante la fase init

@nk.cmd( 'Nuke/MyCmdMenu/MyCmd' )



De forma individual apuntando a una funcion, observa que el lambda se utiliza para forzar el acceso a atributos del modulo nk.nscript y provocar por ende la reevaluacion del modulo si hubiera cambiado

nk.cmd.add_command( 'Nuke/File/Clear', lambda: nk.script.script_clear() )



