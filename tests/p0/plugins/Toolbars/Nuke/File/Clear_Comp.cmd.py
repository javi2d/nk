
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = 'Clear' , shortcut = '' ):

	nk.script.script_clear()


