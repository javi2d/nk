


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


__mod__ = mdl.uber.uberModule()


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



def click_info():

	selected = nuke.selectedNodes()
	n = nuke.createNode( 'Dot' )
	xpos = n.xpos()
	ypos = n.ypos()
	conn = n.input(0)
	nuke.undo()
	[n.setSelected(True) for n in selected ]
	return conn , xpos , ypos








'group'

def selection_centroid():

	nodes = nuke.selectedNodes()

	assert nodes, 'No selected nodes'

	xpos = sum( [ n.xpos() for n in nodes ] )/len(nodes)
	ypos = sum( [ n.ypos() for n in nodes ] )/len(nodes)

	return xpos,ypos

