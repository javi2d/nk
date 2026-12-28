

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk



def invoke( route = f'Nodes/Dev/{__name__}' , shortcut = '' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )



def onBuild():

	with nk.Tab( __name__ ):
		nk.PyScript_Knob( 'press_me' , 'press me!' )




def onUserCreate():

	print( 1111 )

	nuke.createNode( 'Blur' )


	# nk.create_unode( 'NoOp.dev' )


	pass


def onCreate():

	print( 2222 )

	node = nuke.thisNode()

	node.knob('User').setFlag( nuke.INVISIBLE )

	'esto hace loop infinito'
	n = nuke.createNode( 'Transform' )

	print( repr(n) )



def knobChanged():
	pass


def press_me():
	print( 'Button Pressed!' )


def autolabel():

	_name = nk.label.full_name(  )

	_data = nk.label.value( 'Blur1.size' )

	return nk.label.join_locals()