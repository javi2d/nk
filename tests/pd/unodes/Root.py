
# user node

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk


__mod__ = mdl.uberModule()


def onBuild():

	with nk.Tab( __name__ ):
		nk.PyScript_Knob( 'press_me' , 'press me!' )
		nk.PyScript_Knob( 'press_me' , 'press me!' )

def onCreate():

	node = nuke.thisNode()
	print( f'Created {node.fullName()}' )


def knobChanged():
	pass


def press_me():
	print( 'Button Pressed23232!' )


