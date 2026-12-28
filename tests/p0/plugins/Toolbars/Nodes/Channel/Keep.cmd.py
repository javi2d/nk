
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = '' ):
	
	nuke.scriptReadText( NODE )



NODE = '''

Remove {
 operation keep
 channels rgba
 name Keep
 label "\[value channels]"
}

'''