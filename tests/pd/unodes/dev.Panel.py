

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

	# with nk.Tab( 'Custom Tab' ):

	nk.PyScript_Knob( 'press_me' , 'press me!' )

	nk.String_Knob( 'data' )

	nk.String_Knob( 'data2' )

	nk.String_Knob( 'data2' )
	
	for i in range(1000):

		nk.String_Knob( f'data{i}' )


def onUserCreate():

	return

	log.info( f'User Created {nuke.thisNode().fullName()}' )



def onCreate():

	return

	log.info( f'Created {nuke.thisNode().fullName()}' )


def knobChanged(): pass


def press_me():
	log.info( 'Button Pressed!' )


def data2():

	print('hello')