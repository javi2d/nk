
import nuke
import nk
import os
import mdl
import time





'logging'
import logging
log = logging.getLogger( mdl.shell(__file__).basename() )

__mod__ = mdl.uberModule()



def autolabel():

	node = nuke.thisNode()

	path = nk.node.filename( node , replace = True )

	if path:

		_bname = nk.label( path.basename() ,  size = 3 , bg = '#053345' )

		_frange = nk.label.frange()
		_size   = nk.label.size()
		_cspace = nk.label.cspace( size = 2 )

	else:

		_res = '---'


	return nk.label.join_locals()

