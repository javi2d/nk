
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = 'FrameHold' , shortcut = '' ):

	nuke.createNode( 'FrameHold' , 'first_frame %s postage_stamp True' % nuke.frame() )