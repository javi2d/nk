


import logging
log = logging.getLogger(__name__)

import os
import sys
import time

from contextlib import contextmanager

import nuke
import mdl
import nk


__mod__ = mdl.uber.uberModule()


##        #######     ###    ########  ######## ########   ######  
##       ##     ##   ## ##   ##     ## ##       ##     ## ##    ## 
##       ##     ##  ##   ##  ##     ## ##       ##     ## ##       
##       ##     ## ##     ## ##     ## ######   ########   ######  
##       ##     ## ######### ##     ## ##       ##   ##         ## 
##       ##     ## ##     ## ##     ## ##       ##    ##  ##    ## 
########  #######  ##     ## ########  ######## ##     ##  ######  


def add_favorite_dir( name , path , *args , **kwargs ):

	path = mdl.shell( path , delegated = 1 )
	name = name or str( path )
	nuke.addFavoriteDir( name , path , *args , **kwargs )



def scan_plugins( root ):

	root = mdl.shell( root , delegated = 1 )

	[ root( p ).mkdir() for p in 'Legacy Menus/Nuke Menus/Nodes'.split() ]

	log.info( f'Scanning plugins at {root}'  )

	for P,D,F in root.walk():
		if P('*.gizmo').glob() or P('*.png').glob(): 
			nuke.pluginAddPath( P )	



def load_plugins( root ):

	root = mdl.shell( root , delegated = 1 )

	if mdl.DEVMODE:

		nk.cmd.add_command( 'Nuke/*Dev/Reload Pipeline', lambda: __mod__.rebuild_pipeline() , shortcut = 'alt+q' )
		nk.cmd.add_command( 'Nuke/*Dev/Rebuild Node', lambda: __mod__.rebuild_node() , shortcut = 'alt+shift+q' )

		__mod__.add_favorite_dir( root.name() , root )

	'commands'

	log.info( f'Loading plugins at {root}'  )

	nk.cmd.load_commands( root )	





def load_nodes( root ):

	root = mdl.shell( root , delegated = 1 ).mkdir()

	log.info( f'Loading unodes at {root}'  )

	'load user nodes'
	for path in root( '*.py' ).glob():
		nk.nscript.load_unode( path  )




########  ######## ########  ##     ## #### ##       ########  
##     ## ##       ##     ## ##     ##  ##  ##       ##     ## 
##     ## ##       ##     ## ##     ##  ##  ##       ##     ## 
########  ######   ########  ##     ##  ##  ##       ##     ## 
##   ##   ##       ##     ## ##     ##  ##  ##       ##     ## 
##    ##  ##       ##     ## ##     ##  ##  ##       ##     ## 
##     ## ######## ########   #######  #### ######## ########  


def rebuild_pipeline():

	nk.cmd.cleanup_commands()

	[ cb() for cb in nk.INIT_CHAIN ] 
	[ cb() for cb in nk.MENU_CHAIN ]

	log.info( 'Pipeline rebuilded' )


def rebuild_node():

	'poner los paneles visibles en una lista y ponerlos tb'

	__mod__.rebuild_pipeline()

	nodes = nuke.selectedNodes() or [ nuke.root() ]

	for n in nodes:

		nk.nscript.rebuild_node( n )

		log.info( f'Rebuild Node {n.Class}' )




########  ########  ########  ######  ######## ########  ######  
##     ## ##     ## ##       ##    ## ##          ##    ##    ## 
##     ## ##     ## ##       ##       ##          ##    ##       
########  ########  ######    ######  ######      ##     ######  
##        ##   ##   ##             ## ##          ##          ## 
##        ##    ##  ##       ##    ## ##          ##    ##    ## 
##        ##     ## ########  ######  ########    ##     ######  


def preset_dict_parse( data ):

	res = {}

	for line in data.split('\n'):
		
		if not line.strip() or line.strip().startswith('#'): continue

		k,v = [ i.strip() for i in line.split(' ',1) ]

		res[k] = v

	return res


def load_ocio_config( knob_config ):

	log.info(' >> Loading OCIO config')
	
	root = nuke.root()
	root.readKnobs( knob_config )

	log.info(' << Loading OCIO config')



def load_preferences_defaults( config ):

	CONFIG = __mod__.preset_dict_parse( config )

	prefs_path = nk.HOME( f"preferences{nuke.env['NukeVersionMajor']}.{nuke.env['NukeVersionMinor']}.nk" )

	if not prefs_path.exists():

		log.info(' >> Setting default preferences')

		prefs_node = nuke.toNode('preferences')

		for k,v in CONFIG.items():

			prefs_node[k].fromScript( v )	


def load_knob_defaults( config ):

	CONFIG = __mod__.preset_dict_parse( config )

	log.info(' Loading Knob Defaults')
	
	for k,v in CONFIG.items():

		nuke.knobDefault( k , v )







