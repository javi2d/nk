
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = '' ):

	nuke.thisKnob().fromScript( 'width/2 height/2' )


