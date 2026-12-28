

import logging
log = logging.getLogger( __name__ )

import os
import sys
import time

import nuke
import mdl
import nk

import __main__

from . import( 

	events,

	)


__mod__ = mdl.uberModule()


setattr( __main__ , __name__ , __mod__ )

ROOT = mdl.shell('.')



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


