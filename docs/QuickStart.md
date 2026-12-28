`nk` es un framework que permite organizar los elementos de los que consta un pipeline de nuke en una estructura lógica ( modulo ) simplificando la gestión y mantenimiento del conjunto de herramientas y codigo.

# From scratch

Vamos a partir de un espacio de trabajo incluido en el plugin path de nuke, por ejemplo la carpeta `$USER/.nuke`. 
- Copiamos el modulo `nk` a esa carpeta.
- Creamos el archivo `init.py` si es necesario.
- Creamos nuestra carpeta de modulo de pipeline `p0` y su `__init__.py`

```
📁 .nuke
	📁 nk
	📁 p0
		📄 __init__.py
	📄 init.py
```

`.nuke/init.py`
```python
import nk
import mdl

import p0
```

Importamos los modulos `nk` y `mdl` ( `mdl` es un submodulo de `nk`) luego importamos el modulo que acabamos de crear `p0`.

`.nuke/p0/__init__.py`
```python
import nk

@nk.startup
def init():	
	'plugin add paths'
	nk.load_plugins()
	
@nk.startup
def menu():

	'commands'
	nk.load_toolbars()

	'unodes'
	nk.load_unodes()

	'knob defaults'
	nk.load_defaults()
```

En el módulo `p0` definimos dos funciones decoradas mediante `nk.startup`. Cada una de estas funciones se evaluará en su etapa/fase correspondiente


A nivel estructural permite compactar un pipeline completo dentro de una carpeta ( módulo ). Puede haber varios de esos modulos importados secuencialmente por ejemplo podriamos tener un modulo de pipe base donde está la funcionalidad comun para todos los proyectos y luego pipes independientes para cada proyecto con sus caracteristicas especiales de cada uno. 





