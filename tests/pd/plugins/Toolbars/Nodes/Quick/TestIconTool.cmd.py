
import nuke
import mdl
import nk

params = { 
	
	'name'     : '',
	'shortcut' : '',

}

def invoke( route = '' , shortcut = '' ):
	pass


a = 300

def onCreate():
	

	print( f'onCreate {nuke.thisNode().fullName()}' )




def blur_value():

	return nuke.thisParent().xpos()



def button1():

	nuke.thisNode().knob('double').setValue(10)