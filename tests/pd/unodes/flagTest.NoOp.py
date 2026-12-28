

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()


def invoke( route = f'Nodes/Dev/{__name__}' , shortcut = '' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )




def onBuild():

	with nk.Tab( 'flagTest' ):
		nk.PyScript_Knob( 'press_me' , 'press me!' )

def onCreate():

	node = nuke.thisNode()
	print( f'Created {node.fullName()}' )


	node['xpos'].clearFlag( nuke.KNOB_CHANGED_ALWAYS )
	node['ypos'].clearFlag( nuke.KNOB_CHANGED_ALWAYS )


def press_me():

	print( 'Button Pressed!' )


def knobChanged():

	knob = nuke.thisKnob()

	kname = knob.name()

	print( kname )
