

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

	'knobs'

	nk.String_Knob( 'data' )
	nk.Int_Knob( 'data2' )
	nk.Link_Knob( 'link', '' , 'Blur1.size' )

	with nk.Tab( 'deps' ):

		nk.PyScript_Knob( 'press_me' , 'press me!' )




'callbacks'

def onCreate():

	node = nuke.thisNode()
	print( f'SRC Created {node.fullName()}' )


def knobChanged():
	pass


def press_me():

	print( 'SRC Button Pressed!' )


def autolabel():

	_name = nk.label.full_name(  )

	_data = nk.label.value( 'data' )

	return nk.label.join_locals()