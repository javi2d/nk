

import logging
log = logging.getLogger(__name__)

import nukescripts
import nuke
import mdl
import nk

__mod__ = mdl.uberModule()


def invoke( route = '' , shortcut = 'shift+r' ):

	'Genera readers a partir de diferentes selecciones'

	write_nodes = [ n for n in nuke.selectedNodes() if n.Class() == 'Write' ]

	if write_nodes:

		[ nk.node.read_from_write( wn ) for wn in write_nodes ]

	else:
		
		'comportamiento de nuke'

		with nuke.lastHitGroup():
			nukescripts.create_read()













