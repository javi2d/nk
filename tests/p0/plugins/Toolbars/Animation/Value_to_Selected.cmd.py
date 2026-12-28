
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = '' ):

	knob  = nuke.thisKnob()
	kname = knob.name()

	#print(kname)

	for n in nuke.selectedNodes():
		if kname in n.knobs():
			value = knob.value()
			n[kname].setValue( value )
			print('~' , n.name() , kname , value)