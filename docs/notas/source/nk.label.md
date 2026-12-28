# PUBLIC INTERFACE

## `nk.label( *args , **kwargs )`
---
Formatea un texto con el tag `<font>` en html4. 

```python
nk.label( 'My text' , color = 'red' , size = 100  )
```

```
<font style="white-space:nowrap" size="100" color="red" face="Consolas">My text</font>
```

## `nk.label.font( content , size = 3 , color = 'Cornsilk' , font = 'Consolas' , bg = None , bold = None , center = None  )`

Lo mismo que llamar a nk.label( ... )





```python


def update_autolabel( node = None ):


def set_temporal_label( node , message , timeout = 1 ):



def bg( content , bg ):

def bold( content ):

def center( content ):

def margin( content ):

def join_locals():



















```