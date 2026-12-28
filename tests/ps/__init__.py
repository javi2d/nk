

import nk


from . import( 

	events,

	)


@nk.startup
def init():	

	'plugin add paths'
	nk.load_plugins()
	

@nk.startup
def menu():

	'commands'
	nk.load_toolbars()

	'unodes'
	nk.load_unodes()

	'knob defaults'
	nk.load_defaults()


