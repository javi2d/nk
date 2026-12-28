
# VARS

```python

MENU_NAMES = [ 'Nuke','Properties','Animation','Viewer','Node Graph' ] # , 'Windows' ,'Axis'
TOOLBAR_NAMES = [ 'Nodes'  ]


ITEM_KEYWORD_ARGS = [ 'shortcut' , 'icon' , 'tooltip' , 'index' , 'readonly' , 'shortcutContext' , 'tag', 'tagTarget', 'node' ]  # 'name' , 'command' ,

MENU_KEYWORD_ARGS = [ 'name' , 'icon' , 'tooltip' , 'index' ] 


ACTIVE_ROUTE = None

```


# PUBLIC INTERFACE

## `@nk.cmd( route , **kwargs )`
---

Decorador que crea un comando que al ejecutarse se evalua la funcion decorada. 

```python
@nk.cmd( 'Nuke/MyCommands/my command' , shortcut = 'ctrl+c' )
def my_command():
	print( 'Hello World!' )
```

La funcion debe estar definida a nivel de módulo ( no puede ser definida dentro de otra funcion por ejemplo ). 

Si la funcion está definida en un uberModulo será interactiva.

## `nk.cmd.route( route )`
---

Context manager para crear una serie de comandos bajo un mismo menu.

```python
with nk.cmd.route('Nodes/MyTools'):
	nk.cmd.add_command( 'my_tool_01' , lambda: ... , shortcut = '' )
	nk.cmd.add_command( 'my_tool_02' , lambda: ... , shortcut = '' )
```


## `nk.cmd.load_folder( root_folder , menu = '' )`
--- 
Carga la estructura de directorios y archivos contenida en `root_folder` como menus y comandos

```python
```

## `nk.cmd.mod()`
---

Acceso al modulo del comando, utilizado por el sistema de tools.

```python
```



## `nk.cmd.add_command( route , cmd , **params )`
---

...

```python
```


## `nk.cmd.add_separator( route = '' , **params )`
---

...

```python
```

## `nk.cmd.add_menu( route , **params )`
---

...

```python
```


## `nk.cmd.remove_command( route , propagate = False )`
---

...

```python
```

## `nk.cmd.cleanup_orphan_commands()`
---

...

```python
```

## `nk.cmd.cleanup_all_commands()`
---

...

```python
```



# PRIVATE

```python

nk.cmd.get_cmd_module( path )
nk.cmd.create_cmd_module( path )
nk.cmd.build_command( path , root , menu = '' )
nk.cmd.cmd_call( path , extra = ''  )

```