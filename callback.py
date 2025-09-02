
'logging'
import logging
log = logging.getLogger(__name__)


from pprint import pprint


import mdl
import nuke
import nk


import os
import sys
import time


import inspect


'''
'''


# APPLIED_CALLBACKS = []



def __call__( self, cbname , *nodeClasses ):

	def deco( fun ):
		return __mod__.add_callback( fun , cbname , *nodeClasses )
	return deco


__mod__ = mdl.uber.uberModule()



   ###    ########  ########  
  ## ##   ##     ## ##     ## 
 ##   ##  ##     ## ##     ## 
##     ## ##     ## ##     ## 
######### ##     ## ##     ## 
##     ## ##     ## ##     ## 
##     ## ########  ########  



def add_callback( fun , cbname , *nodeClasses ):
	
	nodeClasses = nodeClasses or [ None ]

	mod_name  = inspect.getmodule( fun ).__name__
	fun_name  = fun.__name__
	
	route = mod_name , fun_name

	for ncls in nodeClasses:
		
		'apply callback'
		__mod__.apply_callback( cbname , ncls , route )

	return fun	


   ###    ########  ########  ##       ##    ## 
  ## ##   ##     ## ##     ## ##        ##  ##  
 ##   ##  ##     ## ##     ## ##         ####   
##     ## ########  ########  ##          ##    
######### ##        ##        ##          ##    
##     ## ##        ##        ##          ##    
##     ## ##        ##        ########    ##    



def current_applied_callbacks( cbname , ncls ):

	container  = vars( nuke ).get( cbname + 's' , {} )
	return [ c for c in container.get( ncls , [] ) if c[0].__name__ == 'nk_generic_callback' ]


def apply_callback( cbname , ncls , route = None ):


	# if ncls == 'Panel': ncls == 'PanelNode'
	
	ADDER  = vars( nuke ).get( 'add' + cbname[0].upper() + cbname[1:] , None )
	
	assert ADDER , f'Invalid callback name -> {cbname}'	

	params = inspect.signature( ADDER ).parameters

	CALLBACKS = nk.USER_CALLBACKS.setdefault( cbname , {} )

	'register callback'
	ROUTES = CALLBACKS.setdefault( ncls , [] )

	if route and route not in ROUTES:
		ROUTES.append(  route )


	if 'nodeClass' in params:
		ncls = ncls or params['nodeClass'].default

	if __mod__.current_applied_callbacks( cbname , '*' ):
		log.debug( f' ~cb *.{cbname} (already applied)' )
		return 	

	if __mod__.current_applied_callbacks( cbname , ncls ):
		log.debug( f' ~cb {ncls}.{cbname} (already applied)' )
		return


	if ncls == '*':

		'cleanup'

		container  = vars( nuke ).get( cbname + 's' , {} )

		for callbacks in container.values():

			matches = [ c for c in callbacks if c[0].__name__ == 'nk_generic_callback' ]

			if matches: 

				log.debug( f'Removing single callbacks for {cbname} (override by *)' )

			callbacks[:] = [ c for c in callbacks if c not in matches ]


	'apply callback if not present'

	def callback_wrapper( cbname = cbname  ):

		def nk_generic_callback( *args , **kwargs ):
			return nk.callback.generic_callback( cbname , *args , **kwargs )

		return nk_generic_callback


	'add callback'

	ADDER  = vars( nuke ).get( 'add' + cbname[0].upper() + cbname[1:] , None )
	assert ADDER , f'Invalid callback name -> {cbname}'	


	if 'nodeClass' in params:

		ncls = ncls or params['nodeClass'].default

		ADDER( callback_wrapper() , nodeClass = ncls )


	else:

		ADDER( callback_wrapper() )


	log.debug( f' +cb {ncls}.{cbname} ' )


# def callback_wrapper( cbname ):

# 	cbname = cbname

# 	def nk_generic_callback( *args , **kwargs ):
# 		return nk.callback.generic_callback( cbname , *args , **kwargs )

# 	return nk_generic_callback







 ######   ######## ##    ## ######## ########  ####  ######  
##    ##  ##       ###   ## ##       ##     ##  ##  ##    ## 
##        ##       ####  ## ##       ##     ##  ##  ##       
##   #### ######   ## ## ## ######   ########   ##  ##       
##    ##  ##       ##  #### ##       ##   ##    ##  ##       
##    ##  ##       ##   ### ##       ##    ##   ##  ##    ## 
 ######   ######## ##    ## ######## ##     ## ####  ######  


# if nuke.GUI:


def global_onCreate():

	node = nuke.thisNode()

	ncls = nuke.thisClass()

	ucls = nk.ACTIVE_UCLS or nuke.value( nk.SEP_NAME , '' ) or ncls

	if ucls not in nk.USER_CLASSES or node.locked() or node.isClone():
		return

	nk.BUILDING = True
	try:
		'Do rebuild node on Panels'
		nk.nscript.build_node( node , ncls , ucls )

	finally:	
		nk.BUILDING = False	

__mod__.add_callback( global_onCreate ,  'onCreate' ,'*'  )		


def root_onCreate():

	nk.ROOT_OFFLINE = False
	lapse = time.time() - nk.ROOT_LAPSE
	log.info( f' >> ROOT ONLINE {lapse:.04f}s' )

__mod__.add_callback( root_onCreate ,  'onCreate' , 'Root'  )	



def root_onDestroy():

	nk.ROOT_OFFLINE = True
	nk.ROOT_LAPSE = time.time()
	log.info( f' >> ROOT OFFLINE' )

__mod__.add_callback( root_onDestroy ,  'onDestroy' , 'Root'  )			



def generic_callback( cbname , *args , **kwargs ):


	kname = None

	if cbname == 'knobChanged':

		'knobChanged micro filter' 
		
		kname = nuke.thisKnob().name()

		if nk.BUILDING or nk.ROOT_OFFLINE:
			return

		if kname in ( 'xpos' , 'ypos'  , 'selected' ): # and not node.shown():
			return


	node = nuke.thisNode()
	ncls = nuke.thisClass()

	ucls = nk.ACTIVE_UCLS or nuke.value( nk.SEP_NAME , '' ) or ncls

	callbacks = __mod__.get_callbacks( cbname , ncls , ucls , kname )

	# log.debug( f'generic >> {(cbname , ncls , ucls , nk.USER_CLASSES)}' )

	res = [ cb( *args , **kwargs ) for cb in callbacks ]

	if cbname == 'autolabel': # and nk.AUTOLABEL:

		results = tuple( r for r in res if r )

		if not results:
			return None

		return __mod__.build_autolabel( results )


	else:

		return res[-1] if res else None



def build_autolabel( results ):

	node = nuke.thisNode()
	
	_name = nk.label( node.fullName() , bold = True  )

	_res = '\n'.join( results )

	node_label = node.knob('label')

	node_label_value = node_label.evaluate() if node_label else ''

	node_label_value = node_label_value or ''

	if node_label_value.strip():

		_ulabel = nk.label(  node_label_value , bg = 'DarkSlateGray' )

	label = nk.label.join_locals()

	label = f'<div style="white-space:nowrap;text-align:center;">{label}</div>'  #overflow: hidden;

	return label



def get_callbacks(  cbname , ncls , ucls , kname = None ):


	if mdl.DEVMODE:

		'devmode module update'

		ucls_path = nk.nscript.get_ucls_path( ucls )
		
		if ucls_path:

			ucls_path.module_update()


	ROUTES = nk.USER_CALLBACKS.get( cbname , {} )

	deps = nk.nscript.get_ucls_dependencies( ucls ) or [ ucls ]

	CHAIN = ROUTES.get( None , [] ) + ROUTES.get( '*' , [] )

	for dep in deps:
		CHAIN += ROUTES.get( dep , [] )

	if not CHAIN:
		return []

	callbacks = []

	for mod_name , fun_name in CHAIN:

		mod = sys.modules[mod_name]

		'node callbacks'

		if kname:

			callbacks.append( getattr( mod , kname , None ) )

		callbacks.append( getattr( mod , fun_name , None ) )		

	callbacks = [ k for k in callbacks if k ]

	res = list( dict.fromkeys(callbacks) )

	return res







































