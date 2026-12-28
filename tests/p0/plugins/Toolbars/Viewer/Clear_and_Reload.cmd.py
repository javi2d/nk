
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = 'Clear and Reload' , shortcut = 'alt+r' ):

	print(888)

	sel = nuke.selectedNodes()

	if not sel:
		
		nuke.clearDiskCache()
		nuke.clearRAMCache()

		if nuke.activeViewer():
			[ nuke.delete( n ) for n in nuke.allNodes( recurseGroups = True ) if n.Class() == 'Viewer' and n != nuke.activeViewer().node() ]

	nodes = sel or nuke.allNodes( recurseGroups = True )
	
	for n in nodes:

		nk.node.reload( n )