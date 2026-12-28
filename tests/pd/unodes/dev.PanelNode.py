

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

	# with nk.TabGroup():

	# nk.PyScript_Knob( 'press_me' , 'press me!' )
	
	with nk.CTester():

		nk.Tester()



	nk.PyScript_Knob( 'press_me' , '<img src="C:/Users/javi/.nuke/proton/My files/dev_simplify/pi/plugins/Nuke/test.png"><br>1000_100' )

	with nk.TabGroup():

		with nk.Tab('AAA'):

			nk.PyScript_Knob( 'press_me' , 'press me!' )


		with nk.Tab('BBB'):

			nk.PyScript_Knob( 'press_me2' , 'press me!' )



def knobChanged(): pass


def onCreate():

	return 

	log.info( f'Created {nuke.thisNode().fullName()}' )

def press_me():
	log.info( 'Button 3344443 Pressed!' )


def press_me2():
	log.info( 'Button2 Pressed!' )