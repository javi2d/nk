
Como definir comandos

``` python

nk.cmd.add_command( 'Nuke/File/Clear', lambda: nk.script.script_clear() )

```


``` python

nk.cmd.load_commands( mdl.shell( './plugins/Menus' ) )

```


``` python

nk.cmd.load_commands( mdl.shell( './dev' ) , menu = 'Nuke/DevTools' )

```


``` python

@nk.cmd( 'Nuke/Edit/SearchReplace' , shortcut = 'ctrl+shift+f' )
def search_replace_panel():
	p = nk.nscript.create_user_node( 'Panel.SearchReplace'  ) # , forceFloat = True

```

