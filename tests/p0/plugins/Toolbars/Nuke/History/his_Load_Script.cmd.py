

params = { 
	
	'name'    : '',
	'shortcut' : 'alt+w',

}


import nk
import nuke
import sys
import os
import mdl


__mod__ = mdl.uberModule()



def invoke( route = '' , shortcut = '' ):


	print( 'OLD FUNCTION' )

	return


	nodes = [ n for n in nuke.selectedNodes() if nk.node.filename( n ) ] or [ None ]

	for node in nodes:

		fbp.history.load_snapshot( node )