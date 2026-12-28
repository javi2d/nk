
# Unodes

Los unodes ( user nodes ) son definiciones de knobs y callbacks, ambas compactadas en un solo archivo, que podemos aplicar a una clase o a una ucls ( user class ) de nodo en nuke.

Vamos a crear un unode sencillo para ir viendo caracteristicas:

**`📄 .nuke/pipe/unodes/Group.py`**
```python

import nuke
import mdl
import nk

class UGroup( nk.Tab ):

	ug_show = nk.PyScript_Knob( 'show' )


def ug_show():
	
	num_nodes = len( nuke.thisNode().nodes() )
	nuke.message( f'This group contains {num_nodes} nodes' )

```


```python
def autolabel():

	_fr = nk.label.frange()
	_size = nk.label.size( size = 3 )

	return nk.label.join_locals()
```



**unodes

nk.nscript.create_user_node( 'Publish' )



```python

```



### unodes Knobs y Tabs


### unodes Callbacks


### unodes Advance



# Callbacks

# Creacion de callbacks de forma programatica


```
nk.callback.add_callback( fun , cbname , *nodeClasses )

@nk.callback('defaultColorspaceMapper' , '*' )
def global_ColorspaceMapper( cs , hint ):


@nk.callback( 'onCreate' , *nk.READERS )
```