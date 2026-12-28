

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

	
	# with nk.Tab( 'portal' ):

	nk.Sep()

	nk.Rebuild()

	nk.ShowAllKnobs()

	nk.Sep()


	nk.PyScript_Knob( 'press_me' , 'press me!' )


def onUserCreate():

	node = nuke.thisNode()

	print( node.knobs() )


def onCreate():



	node = nuke.thisNode()
	print( f'Created {node.fullName()}' )


def knobChanged():
	pass


def press_me():

	print( 'Button Pressed!' )



