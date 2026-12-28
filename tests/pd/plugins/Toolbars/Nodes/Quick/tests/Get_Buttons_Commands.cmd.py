
import nuke
import mdl
import nk

params = { 
	
	'name'     : '',
	'shortcut' : '',

}

def invoke( route = '' , shortcut = '' ):
	
	n = nuke.selectedNode()

	ks = [ k for k in n.allKnobs() if isinstance( k , nuke.Script_Knob ) ]

	print( ks )


	print( n['export_as_gizmo'].command() )

