
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'i' ):

	import nuke

	with nuke.activeGroup() as group:

		if nuke.selectedNodes():

			if nuke.selectedNode().Class() in [ 'Group' , 'LiveGroup' , 'Root']:
				nuke.showDag( nuke.selectedNode() )
			else:
				nuke.display("nukescripts.getallnodeinfo()", nuke.selectedNode() ) 
		else:
			nuke.showDag( nuke.Root() )
			#nuke.display("nukescripts.getallnodeinfo()", nuke.Root() )