# VARS

```python
nk.AUTOLABEL_WRAP_TEMPLATE = '<div style="white-space:nowrap;text-align:center;">%s</div>'

nk.AUTOLABEL_NAME_TEMPLATE   = '<span>%s</span>'

nk.AUTOLABEL_LABEL_TEMPLATE  = '<span style="background-color: DarkSlateGray;">%s</span>'
```



# PUBLIC

```python
@nk.callback( cbname , *nodeClasses )
nk.callback.add_callback( fun , cbname , *nodeClasses )
```



# EVENTS

```python

nk.callback.global_onCreate():

nk.callback.root_onCreate():

nk.callback.root_onDestroy():

nk.callback.generic_callback( cbname , *args , **kwargs ):

nk.callback.build_autolabel( results ):

```


# PRIVATE

```python

nk.callback.get_callbacks_chain(  cbname , ncls , ucls , kname = None ):

nk.callback.current_applied_callbacks( cbname , ncls ):

nk.callback.apply_callback( cbname , ncls , route = None ):

```