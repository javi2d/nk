
import nuke
import mdl
import nk

params = { 
	
	'name'     : '',
	'shortcut' : '',

}

def invoke( route = '' , shortcut = '' ):
	pass


def knobChanged():

	kname = nuke.thisKnob().name() 

	if kname in 'inputChange refresh'.split():

		group = nuke.thisNode()

		fdeps = group.fileDependencies( nuke.frame() , nuke.frame() )

		for node , fnames in fdeps:

			print( node.name() , fnames  )


		# i0 = group.input(0)




		# print(1)


def autolabel():

	# return nuke.value( 'icon' )

	return None