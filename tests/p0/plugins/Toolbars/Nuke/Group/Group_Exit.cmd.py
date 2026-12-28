
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'u' ):
		
	with nuke.activeGroup() as group:

		if group != nuke.root():

			nuke.tabClose()
			nuke.showDag( nuke.thisParent() )

			with nuke.thisParent():
				# nuke.zoomToFitSelected()

				nuke.zoom( 1.5 , ( group.xpos()  , group.ypos()  ) )


				# - group.width()/2 - group.height()/2

	#nuke.zoom( .1 , ( node.xpos() , node.ypos() ) )

		