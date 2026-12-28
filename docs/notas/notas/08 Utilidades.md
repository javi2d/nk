






# Utilidades

nk.read.relink( node )

nk.node.filename( node )	


nk.relink()

nk.script.script_path()



nk.label.clear_label_cache()

nk.node.swap_paths( node )

nk.sync.sync_reader( node , trg  )

nk.node.select_connected()  y amigos

nk.node.prev_node_version( node )

nk.utils.fix_hiero_shortcuts()

owned = nk.script.script_owned()
owned_tag = '(owned)' if owned else '(locked)'


'ownership'
nk.script.script_release_ownership()

nk.node.set_focus( 'sr_find' )


with nk.USER_DATA.data() as data:
	last = data.setdefault( 'SEARCH_REPLACE' , ( '' , '' ) )
	
hacer un parametro prefix


with nk.USER_DATA.data() as data:

--- hacer un script loco de acceso, varios threads y varios multiprocesses



nk.sync( 'Publish' , couples ).start( workers )



nk.read.load()

## -------------------
nk.HOME o a las variables definidas 

==@nk.on_init

**pipeline

nk.pipeline.load_preferences_defaults

==@nk.on_menu

==nk.pipeline.load_plugins( './plugins/Menus' )

==nk.pipeline.load_nodes( './unodes' )

nk.pipeline.rebuild_node()

nk.pipeline.rebuild_pipeline()



addUserKnob {22 exec T nk.cmd.context().button() +STARTLINE}



