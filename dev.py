
'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys
import time

from contextlib import contextmanager

import nuke
import mdl
import nk


__mod__ = mdl.uber.uberModule()



# def build_template( root ):

# 	root = mdl.shell( root )

# 	toolbars = 'Nuke', 'Windows', 'Nodes', 'Properties', 'Animation', 'Viewer' ,'Node Graph' ,'Axis' ,



def rebuild_node():


	'poner los paneles visibles en una lista y ponerlos tb'

	nodes = nuke.selectedNodes() or [ nuke.root() ]

	for n in nodes:

		nk.nscript.rebuild_node( n )


# nk.cmd.add_command( 'Properties/Rebuild Node', lambda: nk.dev.rebuild_node() )



def rebuild_pipeline():


	[ cb() for cb in nk.INIT_CHAIN ] 
	[ cb() for cb in nk.MENU_CHAIN ]

	log.info( 'Pipeline rebuilded' )


# nk.cmd.add_command( 'Nuke/Rebuild', lambda: nk.dev.rebuild_pipeline() )














	
	