
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = 'Close Comp' , shortcut = 'ctrl+w' ):
	nk.script.script_close()

