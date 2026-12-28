


# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Javier Garcia ( javi2d )



'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys
import time

import inspect

import nuke
import nukescripts



try:
	import PySide2 as pyside
except:
	import PySide6 as pyside

from . import mdl




'Paths'
HOME  = mdl.shell('$HOME/.nuke')

'Esto convertirlo en project'
SANDBOX = HOME( 'sandbox' )


'Data'
USER_DATA =  mdl.data( HOME( 'user.json' ) )




'STATIC VARIABLES'

'Callbacks'
EXECUTING = False
BUILDING = False

ROOT_OFFLINE = True
# nk.FRAME_CHANGED = time.time()	

USER_CALLBACKS = {}

KNOBCHANGEDS = {}

CMD_ROOTS = []

'nscript'

ACTIVE_UCLS = []

PANELS = {}

USER_NODES = []


'node classes groups'
READERS = 'Read ReadGeo2 GeoImport1 Camera3 Camera4 DeepRead1 AudioRead1'.split()
WRITERS = 'Write GeoExport WriteGeo'.split()

TAG = 'NK_TAG'

PLUGIN_PATHS = []



@property
def ucb( self ):

	'contextual'

	return nk.nscript.user_callback( nuke.thisNode() , nuke.thisKnob() )

@property
def umod( self ):

	'contextual'

	return nk.nscript.user_module( nuke.thisNode() )


'esto debe ir aqui, justo tras las variables y antes de la importacion de submodulos'
__mod__ = mdl.uberModule()



########  #### ########  ######## 
##     ##  ##  ##     ## ##       
##     ##  ##  ##     ## ##       
########   ##  ########  ######   
##         ##  ##        ##       
##         ##  ##        ##       
##        #### ##        ######## 


TOOLBARS = [ 'Nuke','Properties','Animation','Viewer','Node Graph' , 'Nodes' , 'Windows' ] # ,  ,'Axis'


def load_plugins():

	root = mdl.shell( '.' , delegated = 1 )( 'plugins' )

	if not root.isdir():

		root( 'Legacy' ).mkdir()
		[ root('Toolbars')( t ).mkdir() for t in __mod__.TOOLBARS ]

	nk.cmd.register_plugins( root , recursive = True )


def load_toolbars():

	root = mdl.shell( '.' , delegated = 1 )( 'plugins/Toolbars' ).mkdir()
	nk.cmd.build_commands( root , menu = '' , recursive = True )



def load_unodes():

	root = mdl.shell( '.' , delegated = 1 )( 'unodes' ).mkdir()
	nk.nscript.register_unodes( root )


def load_defaults():

	root = mdl.shell( '.' , delegated = 1 )

	'knob defaults'
	nk.startup.load_knob_defaults( root( 'global.defaults.txt' ) )
	nk.startup.load_knob_defaults( nk.HOME( 'user.defaults.txt' ) )






 ######  ########  ########    ###    ######## ######## 
##    ## ##     ## ##         ## ##      ##    ##       
##       ##     ## ##        ##   ##     ##    ##       
##       ########  ######   ##     ##    ##    ######   
##       ##   ##   ##       #########    ##    ##       
##    ## ##    ##  ##       ##     ##    ##    ##       
 ######  ##     ## ######## ##     ##    ##    ######## 


def create_unode_scripting( ucls , **kwargs ):

	pass






def create_unode( ucls , params = '' , restore = False , inpanel = True , forceFloat = False ,  pane = 'Properties.1' ):

	'ucls = xx.XX.py'

	if isinstance( params , dict ):
		params = ' '.join( [ f'{k} "{v}"' for k,v in params.items() ] )

	umod = sys.modules.get( ucls , None )

	assert umod , f'Not registered ucls -> {ucls}'

	ncls = ucls.split('.')[-2]

	log.debug( f'create node of {umod.__file__}' )

	with nk.nscript.active_user_class( ucls ):

		if ncls == 'Panel':

			panel = nk.PANELS.get( ucls , None )

			if restore and panel:

				nk.nscript.build_node( panel._PythonPanel__node , ucls )

			else:

				title = ucls.split('.')[0]

				panel = nukescripts.PythonPanel( title , ucls )

				nk.PANELS[ ucls ] = panel

			panel.addToPane( nuke.getPaneFor( pane ) )

			return panel


		elif ncls == 'PanelNode':

			pnode = nk.PANELS.get( ucls , None )

			if restore and pnode:

				nk.nscript.build_node( pnode , ucls )

			else:

				pnode = nuke.createNode( 'PanelNode' , params  ) #, inpanel = False
				
				nk.PANELS[ ucls ] = pnode

			pnode.showControlPanel( forceFloat = forceFloat )

			return pnode

		else:

			'regular node'

			node_name = ucls.replace( '.' , '_' )

			'inpanel define la forma de crear el nodo'

			params = f'name {node_name} ' +  params

			with nuke.lastHitGroup():

				node = nuke.createNode( ncls , params , inpanel = inpanel )

				if forceFloat:

					node.showControlPanel( forceFloat = forceFloat )


			return node



def hide_user_tab( node ):

	user_tab = node.knobs().get( 'User' , None )

	if not user_tab:

		user_tab = nuke.Tab_Knob( 'User' )
		node.addKnob( user_tab )

	user_tab.setFlag( nuke.INVISIBLE )


def hide_all_tabs( node ):

	[ k.setFlag( nuke.INVISIBLE )	 for k in node.allKnobs() if isinstance( k, nuke.Tab_Knob ) ]



# class Unode:

# 	def __init_subclass__(cls, **kwargs):

# 		super().__init_subclass__(**kwargs)
# 		print(f"Se acaba de definir la subclase: {cls.__name__}")






########  #######   #######  ##        ######  
   ##    ##     ## ##     ## ##       ##    ## 
   ##    ##     ## ##     ## ##       ##       
   ##    ##     ## ##     ## ##        ######  
   ##    ##     ## ##     ## ##             ## 
   ##    ##     ## ##     ## ##       ##    ## 
   ##     #######   #######  ########  ######  




def add_favorite_dir( name , path , *args , **kwargs ):

	path = mdl.shell( path , delegated = 1 )
	name = name or path.basename()
	nuke.addFavoriteDir( name , path , *args , **kwargs )






	# path.archive()



#### ##     ## ########   #######  ########  ########  ######  
 ##  ###   ### ##     ## ##     ## ##     ##    ##    ##    ## 
 ##  #### #### ##     ## ##     ## ##     ##    ##    ##       
 ##  ## ### ## ########  ##     ## ########     ##     ######  
 ##  ##     ## ##        ##     ## ##   ##      ##          ## 
 ##  ##     ## ##        ##     ## ##    ##     ##    ##    ## 
#### ##     ## ##         #######  ##     ##    ##     ######  



import nk

import __main__

setattr( __main__ , __name__ , __mod__ )


from . import ( 

	startup,

	proto,

	callback,
	cmd,

	dev,

	events,

	gsv,
	
	label,
	node,
	nscript,

	# pipe,

	script,

	task,

	# tool,

	)

# __mod__.proto.init()