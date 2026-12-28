

import nk
import mdl
import nuke

__mod__ = mdl.uberModule()

def autolabel():

	node = nuke.thisNode()

	ff,lf = node['first_frame'].value(),node['last_frame'].value()
	
	_frange = nk.label( f'{int(ff)}-{int(lf)}' )
	
	return nk.label.join_locals()


