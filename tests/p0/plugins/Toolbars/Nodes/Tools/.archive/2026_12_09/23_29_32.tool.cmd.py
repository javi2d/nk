
import nuke
import mdl
import nk

import math




params = { 
	
	'name'     : '',
	'shortcut' : '',

}

def invoke( route = '' , shortcut = '' ):
	pass







def button():

	print( nuke.openPanels() )
	print( 'sadasdas' )


def knobChanged():
	pass


def autolabel():

	print(2)

	return nuke.tcl('value double')


def hello():
	print( 5555 )
	return 'hello!!!'


def double():

	knob = nuke.thisKnob()


	print( 1 , knob.name()  ) #knob.value()


	# print( knob.name() ,  knob.value() )

	frame = nuke.frame()
	return math.sin( frame )