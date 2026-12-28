
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'shift+e' ):

	sel_nodes = nuke.selectedNodes()

	if sel_nodes:
		
		'REVEAL ACTIVE FOLDER'

		paths = [ nk.node.filename( node ) for node in sel_nodes ] 

		# print( 3333, paths , len(paths))

		if len( paths )>1:
			if not nuke.ask( 'Reveal %s active folders?' % len(paths) ):
				return

		for path in paths:

			path = path.parent() if path.ext() else path

			if path.isdir():
				
				path.reveal()
			
			else:

				last_version = path.last_version()

				if last_version.isdir():

					last_version.reveal()


	else:

		script = nk.script.script_path()

		if script:

			script.parent().reveal()

		else:

			mdl.shell( '$NUKE_TEMP_DIR' ).reveal()

		



		


