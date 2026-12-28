
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'alt+down' ):

	'ALT DOWN'

	for node in nuke.selectedNodes():
		

		if node.Class() == 'Write' and node['wm_enable'].value():
		
			node['wm_overwrite_mode'].setValue( True )
			
			node['reload'].execute()

		elif node.Class() == 'LiveGroup':

			nk.node.decrement_node_version( node )

		else:

			nk.node.prev_node_version( node )

