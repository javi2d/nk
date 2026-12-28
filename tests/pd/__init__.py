

import logging
log = logging.getLogger( __name__ )


import sys

import nuke

import nk
import mdl

import __main__


from . import( 

	events,

	project,
	history,
	render,


	)


__mod__ = mdl.uberModule()

setattr( __main__ , __name__ , __mod__ )

ROOT = mdl.shell('.')


@nk.startup
def init():	

	nk.load_plugins()

@nk.startup
def menu():

	'extensions'
	nk.dev.activate_devtools()

	nk.load_toolbars()

	'unodes'
	nk.load_unodes()

	'fav'
	nk.add_favorite_dir( None , '.' )

	# __mod__.project.activate()

	