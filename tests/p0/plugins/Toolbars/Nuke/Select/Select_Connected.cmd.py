
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'shift+a' , shortcutContext = 2 ):	
	'Selecciona los nodos conectados por entradas a los nodos seleccionados'

	nk.script.select_connected()
