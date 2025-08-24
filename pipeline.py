


import logging
log = logging.getLogger(__name__)

import os
import sys

import nuke
import mdl
import nk

__mod__ = mdl.uber.uberModule()


def init():

	paths = './plugins/Legacy ./plugins/Menu/Nuke ./plugins/Menu/Nodes ./unodes'.split()

	for path in paths:
		mdl.shell( path , delegated = 1 ).mkdir()

	plugins = mdl.shell( './plugins' , delegated = 1 )
	
	'recursively add folders to nuke plugin path'

	for P,D,F in plugins.walk():
		if P('*.gizmo').glob() or P('*.png').glob(): 
			nuke.pluginAddPath( P )


def menu():

	'commands'
	nk.cmd.load_commands( mdl.shell( './plugins/Menu' , delegated = 1 ) )

	'load user nodes'
	for path in mdl.shell('./unodes/*.py' , delegated = 1 ).glob():
		nk.nscript.load_unode( path  )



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







