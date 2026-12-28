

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

	with nk.Tab( 'tool' ):
		
		nk.PyScript_Knob( 'press_me' , 'press me!' )

		nk.Double_Knob( 'size' , ''  )


def knobChanged(): pass


def onCreate():

	n = nuke.thisNode()

	for k in n.allKnobs():

		if k.name() == nk.TAG:
			break

		k.setFlag( nuke.INVISIBLE )

def xpos():

	print( nuke.thisKnob().value() )


def press_me():

	print( 'Button Pressed!' )


def publish():

	print(888)


