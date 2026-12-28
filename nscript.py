



import logging
log = logging.getLogger(__name__)

import os
import sys
import time


import nuke
import mdl
import nk

import nukescripts

import inspect
import types

import functools

import copy
from contextlib import contextmanager

import pprint




__mod__ = mdl.uberModule()




########  ########  ######   ####  ######  ######## ######## ########  
##     ## ##       ##    ##   ##  ##    ##    ##    ##       ##     ## 
##     ## ##       ##         ##  ##          ##    ##       ##     ## 
########  ######   ##   ####  ##   ######     ##    ######   ########  
##   ##   ##       ##    ##   ##        ##    ##    ##       ##   ##   
##    ##  ##       ##    ##   ##  ##    ##    ##    ##       ##    ##  
##     ## ########  ######   ####  ######     ##    ######## ##     ## 




def register_unodes( root ):

	root = mdl.shell( root , delegated = 1 ).mkdir()

	# log.info( f'{root}'  )

	'load user nodes'

	for path in sorted( root( '*.py' ).glob() ):

		__mod__.register_user_node( path )


	# nuke.scriptExit( discardChanges=True )





def register_user_node( path ):

	'module path'
	path = mdl.shell( path , delegated = 1 ) # '../Group.test.py'

	# ucls = path.basename()

	'template'
	if path.size() == 0:
		path.write( __mod__.NODE_TEMPLATE )


	'user module'
	
	ucls = path.basename()

	umod = mdl.userModule(  path , __knobs__ = [] , __dep__ = ucls ) # 
	

	invoker = getattr( umod , 'invoke' , None )

	if invoker:

		args, params = mdl.signature( invoker )
		route = params.pop( 'route' , ucls )

		'esto no va por el mecanismo de invoke de cmd'
		nk.cmd.add_command( route , lambda umod = umod : umod.invoke() , **params )	

	else:

		if '.' in path.name(): # compound user classes

			nk.cmd.add_command( ucls , lambda ucls = ucls : nk.create_unode( ucls )  )	


	'__dep__'

	dep_path = umod.__file__.parent()( umod.__dep__ )

	dep_bname = dep_path.basename()

	dep_mod = sys.modules.get( dep_bname )

	if not dep_mod:

		dep_mod = mdl.userModule(  dep_path , __knobs__ = [] , __dep__ = dep_bname ) # 

	if ucls not in nk.USER_NODES:		
		nk.USER_NODES.append( ucls )

	'apply callbacks'

	cbs = nk.callback.apply_callbacks( ucls , dep_mod )

	# log.info( f'\n\n\t+unode {ucls} {dep_bname} {cbs}\n')


##     ##  ######  ##        ######  
##     ## ##    ## ##       ##    ## 
##     ## ##       ##       ##       
##     ## ##       ##        ######  
##     ## ##       ##             ## 
##     ## ##    ## ##       ##    ## 
 #######   ######  ########  ######  


@contextmanager
def active_user_class( ucls ):

	nk.ACTIVE_UCLS.append( [ ucls , None ] )

	try:
		yield 
	
	finally:

		nk.ACTIVE_UCLS.pop()


def get_active_user_class( node ):

	active_ucls = None

	if nk.ACTIVE_UCLS:

		last = nk.ACTIVE_UCLS[-1]

		if last[1] == None:

			log.debug( f'Active User Class {last[0]} assigned to {repr(node)}' )

			last[1] = node

		if last[1] == node:

			active_ucls = last[0]






	return active_ucls	




##     ## ##     ##  #######  ########  
##     ## ###   ### ##     ## ##     ## 
##     ## #### #### ##     ## ##     ## 
##     ## ## ### ## ##     ## ##     ## 
##     ## ##     ## ##     ## ##     ## 
##     ## ##     ## ##     ## ##     ## 
 #######  ##     ##  #######  ########  





def user_module( node ):

	while 1:

		ucls = __mod__.get_ucls_value( node )

		mod = sys.modules.get( ucls , None ) if ucls else None

		if mod:

			if not isinstance( mod , mdl.UberModuleBase ):

				mdl.module_update( mod )

			return mod

		node = node.parent()

		if not node or node == nuke.root():
			break		



def user_callback( node , knob ):

	'no sabemos si llama knobchanged'

	umod = __mod__.user_module( node )

	if not umod: return

	if nk.callback.filter_knobChanged():
		return

	cb = getattr( umod , knob.name() , None )

	return cb() if cb else None



def edit_ucls_code( node ):

	mod = __mod__.user_module( node )

	if mod:

		os.startfile( mod.__file__ )


def add_ucls_knob( node , tag ):

	if not ( tag_knob := __mod__.get_ucls_knob( node ) ):

		tag_knob = nuke.Text_Knob( nk.TAG , '&darr;' , tag )	

		node.addKnob(  tag_knob  )

	tag_knob.setFlag( nuke.DISABLED )
	tag_knob.setFlag( nuke.ENDLINE )		

	tag_knob.setValue( tag )

	return tag_knob	


def remove_ucls_knob( node ):

	if ( tag_knob := __mod__.get_ucls_knob( node ) ):

		node.removeKnob( tag_knob )

		return tag_knob


def get_ucls_knob( node ):

	return node.knobs().get( nk.TAG , None )


def get_ucls_value( node ):

	if ( tag_knob := __mod__.get_ucls_knob( node ) ):

		return tag_knob.value().strip()





######## ######## ##     ## ########  ##          ###    ######## ######## 
   ##    ##       ###   ### ##     ## ##         ## ##      ##    ##       
   ##    ##       #### #### ##     ## ##        ##   ##     ##    ##       
   ##    ######   ## ### ## ########  ##       ##     ##    ##    ######   
   ##    ##       ##     ## ##        ##       #########    ##    ##       
   ##    ##       ##     ## ##        ##       ##     ##    ##    ##       
   ##    ######## ##     ## ##        ######## ##     ##    ##    ######## 



NODE_TEMPLATE = '''
# user node

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk


__mod__ = mdl.uberModule()


def onBuild():

	with nk.Tab( __name__ ):
		nk.PyScript_Knob( 'press_me' , 'press me!' )

def onCreate():

	node = nuke.thisNode()
	print( f'Created {node.fullName()}' )


def knobChanged():
	pass


def press_me():
	print( 'Button Pressed!' )


'''




########  ##     ## #### ##       ########   
##     ## ##     ##  ##  ##       ##     ##  
##     ## ##     ##  ##  ##       ##     ##  
########  ##     ##  ##  ##       ##     ##  
##     ## ##     ##  ##  ##       ##     ##  
##     ## ##     ##  ##  ##       ##     ##  
########   #######  #### ######## ########   


# @contextmanager
# def building():

# 	nk.BUILDING = True

# 	try:
# 		yield

# 	except:
# 		raise

# 	finally:
	
# 		nk.BUILDING = False	



def rebuild_node( node ):

	'Esto hace rebuild a un nodo ya creado y activo'

	# sep	= __mod__.get_sep_knob( node )

	sep	= __mod__.get_ucls_knob( node )

	if not sep:

		log.warn( f' Tag not found in {repr( node )}')
		return

	'reset timestamp to force rebuild'
	sep.setTooltip( '' )

	ucls = __mod__.get_ucls_value( node)

	__mod__.build_node( node , ucls )







def build_node( node , ucls ): 

	'ucls = xx.XX.py'

	'Solo se pueden construir uclasses que tengan umod'

	'de rebuild viene el propio tag'
	'de oncreate '

	# print( 'build_node(..)' , ucls )

	# with building():

	umod = sys.modules.get( ucls , None )

	if not umod: return

	'__dep__'

	dep_path = umod.__file__.parent()( umod.__dep__ )

	dep_ucls = dep_path.basename()

	umod = sys.modules.get( dep_ucls )		

	if not umod: return

	timestamp = str( umod.__file__.mtime() )

	sep = __mod__.get_ucls_knob( node )

	# print( 'build_node(..)' , ucls , timestamp , sep.tooltip() )

	'avoid rebuild'
	if sep and sep.tooltip() == timestamp:		
		return

	print( 'build_node(..)' , ucls )

	'reset __knobs__'
	umod.__knobs__[:] = []

	'compute knobs'
	
	getattr( umod, 'onBuild' , lambda: None )()

	'cleanup'
	prev_values = {}

	removed = []

	if sep:

		for knob in reversed( node.allKnobs() ):   #node.knobs().items()

			removed.append( knob )				
			node.removeKnob( knob )
			if knob == sep:
				break					

	sep = nk.nscript.add_ucls_knob( node , dep_ucls )

	'set timestamp'
	sep.setTooltip( timestamp )

	'si no salvas el script esto no se guarda'


	if node.Class() == 'PanelNode' and umod.__knobs__ and isinstance( umod.__knobs__[0] , nuke.Tab_Knob ):
		node.addKnob( nuke.BeginTabGroup_Knob() )

	'add knobs'
	for knob in umod.__knobs__:

		kname = knob.name()

		'restore values'

		match = [ k for k in removed if k.name() == kname and k.Class() == knob.Class() ]

		if match:

			knob.fromScript( match[0].toScript( context = None ) )
			knob.setTooltip( match[0].tooltip() )


		'Dupes'
		if kname in node.knobs():

			if isinstance( knob , nuke.Tab_Knob ):				
				knob.setLabel( f'[!] {knob.label()}' )
			
			else:
				warning = '<span style="color:red">[!]</span>'
				knob.setLabel( f'{warning} {knob.label()}' )

		node.addKnob( knob )

	log.info( f'<< Built Node: {node.fullName()} [{ucls}/{dep_ucls}]' )



