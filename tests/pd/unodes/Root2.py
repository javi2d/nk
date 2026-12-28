

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk


def onBuild():

	with nk.Tab( __name__ ):
		nk.PyScript_Knob( 'press_me' , 'press me!' )


		nk.String_Knob( 'press_me3' , 'press me!' )

def onUserCreate():

	print( 777777 )
	
	# nk.hide_all_tabs( nuke.thisNode() )



def onCreate():

	node = nuke.thisNode()
	print( f'Created {node.fullName()}' )


def knobChanged():
	pass


def press_me():
	print( 'Button Pressed!' )


