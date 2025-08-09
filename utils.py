


import logging
log = logging.getLogger(__name__)

import sys
import time

import nuke
import nukescripts

import mdl
import nk

from contextlib import contextmanager


FIXED_HIERO_SHORTCUTS = False


__mod__ = mdl.uberModule()


def fix_hiero_shortcuts():


	if not __mod__.FIXED_HIERO_SHORTCUTS:

		from hiero.ui import findMenuAction

		cmds = 'Previous Pane','Next Pane','Previous Tab','Next Tab'

		'fix hiero shortcuts'
		[  findMenuAction( cmd ).setShortcut( nk.pyside.QtGui.QKeySequence() ) for cmd in cmds ]

		__mod__.FIXED_HIERO_SHORTCUTS = True


def hiero_player():

	pass

	# import hiero.core
	# # hiero.core.isHieroPlayer = lambda: True

	# print( hiero.core.isHieroPlayer , hiero.core.isHieroPlayer() )

	# hiero.core.isHieroPlayer = fakeIsHieroPlayer

	# print( hiero.core.isHieroPlayer )




def capture_viewer( trg ):
	
	'capture viewer frame'
	viewer = nuke.activeViewer().node()
	viewer.capture( trg + '.jpg' )


def rgb2hex( r = 0 , g = 0 , b = 0 ):

	return int('%02x%02x%02x%02x' % (r*255,g*255,b*255,1),16)




##     ## ##    ## ########   #######  
##     ## ###   ## ##     ## ##     ## 
##     ## ####  ## ##     ## ##     ## 
##     ## ## ## ## ##     ## ##     ## 
##     ## ##  #### ##     ## ##     ## 
##     ## ##   ### ##     ## ##     ## 
 #######  ##    ## ########   #######  



@contextmanager
def undo_group():

	undo = nuke.Undo()

	undo.begin()
	try:
		yield
	except:
		raise
	finally:
		undo.end()



@contextmanager
def undo_disabled():

	undo = nuke.Undo()

	undo.begin()
	undo.disable()
	try:
		yield
	except:
		raise
	finally:
		undo.enable()
		undo.end()




########     ###     ######   
##     ##   ## ##   ##    ##  
##     ##  ##   ##  ##        
##     ## ##     ## ##   #### 
##     ## ######### ##    ##  
##     ## ##     ## ##    ##  
########  ##     ##  ######   



def click_pos():

	selected = nuke.selectedNodes()
	n = nuke.createNode( 'Dot' )
	pos = n.xpos(),n.ypos()
	nuke.undo()
	[n.setSelected(True) for n in selected ]
	return pos


'group'

def selection_centroid():

	nodes = nuke.selectedNodes()

	assert nodes, 'No selected nodes'

	xpos = sum( [ n.xpos() for n in nodes ] )/len(nodes)
	ypos = sum( [ n.ypos() for n in nodes ] )/len(nodes)

	return xpos,ypos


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



def load_preferences_default( knob_config ):

	CONFIG = __mod__.preset_dict_parse( knob_config )

	prefs_path = nk.HOME( f"preferences{nuke.env['NukeVersionMajor']}.{nuke.env['NukeVersionMinor']}.nk" )

	if not prefs_path.exists():

		log.info(' >> Setting default preferences')

		prefs_node = nuke.toNode('preferences')

		for k,v in CONFIG.items():

			prefs_node[k].fromScript( v )	


def load_knob_defaults( knob_config ):

	CONFIG = __mod__.preset_dict_parse( knob_config )

	log.info(' Loading Knob Defaults')
	
	for k,v in CONFIG.items():

		nuke.knobDefault( k , v )