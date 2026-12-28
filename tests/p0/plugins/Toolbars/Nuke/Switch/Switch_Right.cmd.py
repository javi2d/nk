
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'alt+right' ):

	double_press = not mdl.clock.elapsed(  .3  )

	nodes = list( nuke.selectedNodes() )

	if nodes:

		while nodes:

			n = nodes.pop()

			if n.Class() == 'Group':

				nodes += n.nodes()
				continue

			knob = n.knob( 'localizationPolicy' )

			if knob:

				knob.setValue( 3 )

				if double_press:

					nuke.local

	else:

		if double_press:

			nuke.localization.setMode('off')

		else:

			nuke.localization.setMode('manual')