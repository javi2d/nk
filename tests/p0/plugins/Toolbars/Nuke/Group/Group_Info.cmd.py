
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = '' ):

	with nuke.activeGroup() as group:
	
		if nuke.selectedNodes():
			nuke.display("nukescripts.getallnodeinfo()", nuke.selectedNode()) 
		else:
			nuke.display("nukescripts.getallnodeinfo()", nuke.Root())#

