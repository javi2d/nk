


'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys

import mdl
import nuke
import nk

import inspect
import importlib


'chains'
INIT_CHAIN = []
MENU_CHAIN = []



def __call__( self , func ):

	__mod__.append( func )

	return func
	

__mod__ = mdl.uberModule()


nuke.pluginAddPath( mdl.shell( 'startup' ) , addToSysPath = False)
	

def append( func ):

	fun_name = func.__name__

	item = inspect.getmodule( func ).__name__ , fun_name

	match fun_name:

		case 'init':

			chain = __mod__.INIT_CHAIN

		case 'menu':

			chain = __mod__.MENU_CHAIN

		case _:

			raise RuntimeError( f'Invalid function name <{fun_name}>. Valid fun names are "init" & "menu"' )

	if item not in chain: chain.append( item )

	return func




def consume( chain ):

	for mod,fun in chain:

		print( f'>> {mod} {fun}' , file = sys.__stdout__ )

		getattr( sys.modules[mod] , fun )()

	while nk.PLUGIN_PATHS:

		path = nk.PLUGIN_PATHS.pop()

		nuke.pluginAddPath( path , addToSysPath = False )

		log.info( f'>> +plugin path {path}' )






########  #### ########  ######## 
##     ##  ##  ##     ## ##       
##     ##  ##  ##     ## ##       
########   ##  ########  ######   
##         ##  ##        ##       
##         ##  ##        ##       
##        #### ##        ######## 


def load_knob_defaults( path ):

	path = mdl.shell( path , delegated = 1 ).mkfile()

	# log.info( f' Loading knob defaults from {path}' )

	params = path.read()

	cur = ''

	res = {}

	for line in params.split('\n'):
		
		if not line.strip() or line.strip().startswith('#'): 
			continue

		items = [ i.strip() for i in line.split(' ',1) ]

		if len(items) == 1:

			k = items[0]
			cur = k
			continue

		k,v = [ i.strip() for i in line.split(' ',1) ]

		if k.startswith('.'):

			k = cur + k

		else:

			cur = k.split('.')[0]

		res[k] = v

	[ nuke.knobDefault( k , v ) for k,v in res.items() ]	

	'write back'



def configure( mod ):

	init = mdl.shell( mod.__file__ )

	if init.size() != 0:
		return

	init.write( __mod__.INIT_CODE )

	root = init.parent()

	events = root( 'events.py' )

	if not events.isfile():

		events.write( __mod__.EVENTS_CODE )

	importlib.reload( mod )	

	log.info( f'\n\nPipeline Configured {root}\n' )








INIT_CODE = '''

import logging
log = logging.getLogger( __name__ )

import os
import sys
import time

import nuke
import mdl
import nk


ROOT = mdl.shell('.')


__mod__ = mdl.uberModule()


import __main__
setattr( __main__ , __name__ , __mod__ )


from . import( 

	events,

	)


@nk.startup
def init():	

	'plugin add paths'
	nk.startup.load_plugins()
	

@nk.startup
def menu():

	'commands'
	nk.startup.load_toolbars()

	'unodes'
	nk.startup.load_unodes()

	'knob defaults'
	nk.startup.load_defaults()


'''




EVENTS_CODE = '''

'logging'
import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import nuke
import mdl
import nk


__mod__ = mdl.uberModule()


@nk.callback( 'onCreate' , 'Root' )
def root_onCreate():
	pass


'''


