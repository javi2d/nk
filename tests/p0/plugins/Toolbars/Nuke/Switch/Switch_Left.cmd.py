
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = 'alt+left' ):

	'do other nodes'

	double_press = not mdl.clock.elapsed(  .3  )

	nodes = list( nuke.selectedNodes() )

	nuke.localization.setMode('on')

	while nodes:

		n = nodes.pop()

		if n.Class() == 'Group':

			nodes += n.nodes()
			continue


		knob = n.knobs().get( 'localizationPolicy' , None ) 

		if knob:

			knob.setValue( 0 )

			if double_press:

				n.forceUpdateLocalization()










