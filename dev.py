


import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import nuke
import nukescripts


import mdl
import nk

import importlib

import inspect


ROOT_LAPSE = time.time()


__mod__ = mdl.uberModule()



########  ######## ##     ## 
##     ## ##       ##     ## 
##     ## ##       ##     ## 
##     ## ######   ##     ## 
##     ## ##        ##   ##  
##     ## ##         ## ##   
########  ########    ###    



def activate_devtools( route = 'Nuke/DevTools' ):

	nk.cmd.add_menu( route ,  tooltip = 'Dev' ) # icon = 'TabScriptEditor.png' ,

	mdl.set_devmode( True )
	
	with nk.cmd.route( route ):

		nk.cmd.add_command( '.', lambda: __mod__.activate_devtools( route )  )

		nk.cmd.add_command( 'Reload Pipeline', lambda: __mod__.reload_pipeline() , shortcut = 'alt+q'  )
		nk.cmd.add_command( 'Rebuild Selected Node', lambda: __mod__.rebuild_node() , shortcut = 'shift+q'  )
		
		nk.cmd.add_separator()
		nk.cmd.add_command( 'Show Hidden Knobs', lambda: __mod__.show_hidden_knobs()  )

		nk.cmd.add_separator()
		nk.cmd.add_command( 'Clear Console', lambda: __mod__.clear_console()  )

		nk.cmd.add_separator()

		nk.cmd.add_command( 'Export Tool ..', lambda: __mod__.export_tool()  )

		nk.cmd.add_command( 'Edit Code ..', lambda: nk.nscript.edit_ucls_code( nuke.selectedNode() )  )

		nk.cmd.add_command( 'Sync Code', lambda: __mod__.sync_code()  )

		nk.cmd.add_command( 'Publish Tool', lambda: __mod__.publish_tool( trg )  )




	nk.callback.add_callback( __mod__.root_onCreate , 'onCreate' , 'Root' )

	nk.callback.add_callback( __mod__.root_onDestroy , 'onDestroy' , 'Root' )



 ######     ###    ##       ##       ########     ###     ######  ##    ##  ######  
##    ##   ## ##   ##       ##       ##     ##   ## ##   ##    ## ##   ##  ##    ## 
##        ##   ##  ##       ##       ##     ##  ##   ##  ##       ##  ##   ##       
##       ##     ## ##       ##       ########  ##     ## ##       #####     ######  
##       ######### ##       ##       ##     ## ######### ##       ##  ##         ## 
##    ## ##     ## ##       ##       ##     ## ##     ## ##    ## ##   ##  ##    ## 
 ######  ##     ## ######## ######## ########  ##     ##  ######  ##    ##  ######  


def root_onCreate():
	
	'Eliminar ROOT_OFFLINE'

	lapse = time.time() - __mod__.ROOT_LAPSE
	
	log.debug( f' 1 ROOT ONLINE {lapse:.04f}s' )


def root_onDestroy():
	
	__mod__.ROOT_LAPSE = time.time()

	log.debug( f' 0 ROOT OFFLINE' )		



 ######  ##     ## ########   ######  
##    ## ###   ### ##     ## ##    ## 
##       #### #### ##     ## ##       
##       ## ### ## ##     ##  ######  
##       ##     ## ##     ##       ## 
##    ## ##     ## ##     ## ##    ## 
 ######  ##     ## ########   ######  


def reload_pipeline():

	'reset variables'

	__mod__.clear_console()

	log.debug( '\n\n>> Pipeline Reload\n' )

	# importlib.reload( mdl )

	nk.startup.consume( nk.startup.INIT_CHAIN )
	nk.startup.consume( nk.startup.MENU_CHAIN )
	
	log.debug( '\n\n<< Pipeline Reload\n\n' )



def rebuild_node( node = None ):

	# __mod__.reload_pipeline()

	nodes = [ node ] if node else nuke.selectedNodes() or [ nuke.root() ]

	for node in nodes:	

		nk.nscript.rebuild_node( node )




# @nk.cmd( 'Nuke/test' )
# def test():

# 	__mod__.hide_system_knobs()




def hide_system_knobs( node = None ):

	sel = nuke.selectedNode() if nuke.selectedNodes() else nuke.root()

	node = node or sel

	nk.node.hide_system_knobs( node )	



def show_hidden_knobs( node = None ):

	sel = nuke.selectedNode() if nuke.selectedNodes() else nuke.root()

	node = node or sel

	nk.node.show_hidden_knobs( node )



def clear_console():

	os.system('cls' if os.name == 'nt' else 'clear')




########  #######   #######  ##       
   ##    ##     ## ##     ## ##       
   ##    ##     ## ##     ## ##       
   ##    ##     ## ##     ## ##       
   ##    ##     ## ##     ## ##       
   ##    ##     ## ##     ## ##       
   ##     #######   #######  ######## 



def export_tool( ):

	node = nuke.selectedNode()

	node.selectOnly()

	assert node.Class() == 'Group' , 'Only groups allowed'

	'exportar un solo nodo y que sea un grupo'

	# mod = __mod__.get_module( node )
	
	mod = nk.nscript.user_module( node )

	tagroot = mdl.shell( mod.__file__ ).tagroot() if mod else None
	
	changed = False

	if not tagroot:

		path = nuke.getFilename( f'Export node {node.fullName()} as tool ...', '*.py' , extension='.py' )

		if not path: return

		tagroot = mdl.shell( path ).tagroot()

		changed = True 


	cmd_file = tagroot + '.cmd.py'
	nk_file = tagroot + '.nk'
	gizmo_file = tagroot + '.gizmo'

	mod_name = cmd_file.basename()

	'apply tag'

	knob = node.knob( nk.TAG )

	if not knob:

		knob = nuke.Text_Knob( nk.TAG , '' )
		node.addKnob( knob )

	knob.setFlag( nuke.DISABLED )
	knob.setFlag( nuke.ENDLINE )

	knob.setValue( mod_name.strip() )

	'archive'
	for path in ( cmd_file, nk_file, gizmo_file ):
		path.archive()

	'export'
	nk_file.write( nk.script.group_to_script() )
	gizmo_file.write(  nk.script.gizmo_to_script() )


	'reload'

	if changed:

		__mod__.reload_pipeline()

	log.debug( f' Exported tool: {cmd_file}' )




def sync_code():

	node = nuke.selectedNode()

	mod = nk.nscript.user_module( node )

	assert mod , f'Not found module on node {repr(node)}'

	log.debug( f'Syncing code from umod {mod.__file__} into {repr(node)}')

	knobs = [ knob for knob in node.allKnobs() if isinstance( knob , nuke.String_Knob ) ]

	chain = []

	for knob in knobs:

		kname = knob.name()

		cb = getattr( mod , kname , None )

		cmd = f'nk.umod.{kname}()'

		cur = knob.getText()

		if cb:

			if not cur:

				knob.setText( cmd )

				log.debug( f'Applied user callback to {kname} {knob}' )

		else:

			if cur == cmd:

				knob.setText( '' )

				log.debug( f'Removed user callback from {kname} {knob}' )

