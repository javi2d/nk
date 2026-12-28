
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'h' ):
	
	n = nuke.createNode( 'TimeClip' , 'name Hold last {first} before 0 after 0')

	n['first'].setValue( nuke.frame() )
