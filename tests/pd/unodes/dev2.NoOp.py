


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

	# nk.BeginTabGroup_Knob()

	with nk.Tab( 'Custom Tab' ):

		# nk.PyScript_Knob( 'press_me' , 'press me!' )

		nk.Boolean_Knob( 'prerender' , 'prerender' )

		# nk.PyEditor_Knob( 'editor' , '' )


def onUserCreate():

	node = nuke.thisNode()

	log.info( f'OnUserCreate {nuke.thisNode().fullName()}' )

	print( 'OUC' )			



def updateUI():

	print( 'UUI' )	

	node = nuke.thisNode()
	
	node['prerender'].value()



def onCreate():

	print( 'OC' )		

	return


def onDestroy():

	pass


def autolabel():

	return 'HHHHH'


def knobChanged():
	knob = nuke.thisKnob()

def press_me():
	log.info( 'Button Pressed!2' )
