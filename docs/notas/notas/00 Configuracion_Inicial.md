
# Configuracion Inicial

Vamos a definir un entorno de desarrollo simple, copiamos las carpetas `mdl` y `nk` a nuestra carpeta de usuario `.nuke`.

Creamos manualmente la estructura del módulo `pipe` que es donde vamos a encapsular todo los elementos que van a conformar nuestro pipeline.

```
📁 $USER
	📁 .nuke
		📄 init.py
		📁 mdl
		📁 nk
		📁 pipe
			📄 __init__.py
```


El archivo `.nuke/init.py` debe quedar tal que así:

**`📄 .nuke/init.py`**

```python
NK_DEVMODE = True

import nuke
import mdl
import nk

import pipe
```

- `NK_DEVMODE` es una de las variables de inicialización del modulo `nk`. Deben definirse antes de la primera carga del módulo `nk`. En este caso la variable activa el modo desarrollador.
- El resto de código es la importación de los módulos requeridos por orden de dependencia.


# Modulos incluidos

`mdl` es un modulo sin dependencias, es un compendio de utilidades para simplificar determinadas tareas.

`nk` lo podriamos considerar un motor para crear pipelines de composicion con nuke.

## mdl

De este módulo podemos destacar los dos elementos mas utilizados:

mdl.shell.Shell() que es una clase para manejo de paths similar a pathlib.Path

mdl.uber.uberModule() que es una clase que permite recargar de forma automatica los modulos en los que se aplica y además permite que se comporten como classes pudiendo definir metodos como `__call__` 

## mdl.uber.uberModule

Esta función se puede utilizar cerca de la cabecera de cualquier modulo en esta forma.

**`📄 .nuke/mod.py`**
```python
import os

def __call__( self ):
	__mod__.main()

DATA = []	

__mod__ = mdl.uber.uberModule()

def main():
	print( 'Hello World!' )
```

**`📄 .nuke/init.py`**
```python
import os
import mod

mod()

os.utime(mod.__file__, None)

mod.main()
```



## mdl.shell

A lo largo del tutorial utilizaremos `mdl.shell` de esta forma



**`📄 .nuke/init.py`**
```python
mdl.shell( './my_path/to_file.txt' )
```

Como podemos ver se utiliza un path relativo con `forward slashes /` ( esto es válido incluso en windows ). Este path resolverá dependiendo del archivo en el que se ejecute y siempre lo hará de forma relativa al directorio donde esté el código contenedor. De esta forma el path resolverá como `.nuke/my_path/to_file.txt`

Si por ejemplo lo utilizamos en un modulo la forma correcta sería esta:

**`📄 .nuke/mod/submod.py`**
```python

def get_path( path ):
	mdl.shell( path , delegated = 1 )
```

**`📄 .nuke/init.py`**
```python
import mod
mod.submod.get_path( './my_path/to_file.txt' )
```

Al utilizar `delegated = 1` estamos diciendo a `shell` que no utilice el archivo donde se evalua sino un nivel superior o sea el caller que es `📄 .nuke/init.py`

Si no utilizamos `delegated = 1` ( valor que por defecto es 0 ) el path resolvería como `.nuke/mod/my_path/to_file.txt`


