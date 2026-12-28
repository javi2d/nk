

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk


__mod__ = mdl.uberModule()


route = f'Nodes/Stamps/{__name__}'


@nk.cmd( route , shortcut = '' )
def create_unode():

	name = __name__.split('.')[0]
	nk.create_unode(  __name__ , f'name {name}'  )



def onBuild():

	with nk.Tab( 'receiver' ):
		nk.String_Knob( 'pid' , 'pid' )


def onCreate():

	node = nuke.thisNode()
	print( f'Created {node.fullName()}' )


def knobChanged():

	n = nuke.thisNode()

	k = nuke.thisKnob()

	print( n.name() , k.name() )


def press_me():

	print( 'Button Pressed!' )



