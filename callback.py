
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
import types
import functools


import nukescripts


def __call__( self, cbname , *nodeClasses ):

	def deco( fun ):
		return __mod__.add_callback( fun , cbname , *nodeClasses )
	return deco





__mod__ = mdl.uberModule()


   ###    ########  ########  
  ## ##   ##     ## ##     ## 
 ##   ##  ##     ## ##     ## 
##     ## ##     ## ##     ## 
######### ##     ## ##     ## 
##     ## ##     ## ##     ## 
##     ## ########  ########  


def add_callback( fun , cbname , *nodeClasses ):

	'Definir callbacks de funciones estaticas'

	if '.<locals>.' in fun.__qualname__:

		raise RuntimeError( 'Unreachable function' )

	mod = inspect.getmodule( fun )

	nodeClasses = nodeClasses or [ None ]
	
	route = fun.__module__ , fun.__qualname__

	for ncls in nodeClasses:
	
		__mod__.register_callback( cbname , ncls , route )

	return fun	



########  ########  ######   ####  ######  ######## ######## ########  
##     ## ##       ##    ##   ##  ##    ##    ##    ##       ##     ## 
##     ## ##       ##         ##  ##          ##    ##       ##     ## 
########  ######   ##   ####  ##   ######     ##    ######   ########  
##   ##   ##       ##    ##   ##        ##    ##    ##       ##   ##   
##    ##  ##       ##    ##   ##  ##    ##    ##    ##       ##    ##  
##     ## ########  ######   ####  ######     ##    ######## ##     ## 


'register'

def register_callback( cbname , ucls , route ):

	ncls = ucls.split('.')[-2] if ucls and '.' in ucls else ucls

	'Este registro se hace con la ncls'

	ROUTES = nk.USER_CALLBACKS.setdefault( cbname , {} ).setdefault( ucls , [] )
	if route not in ROUTES:
		ROUTES.append( route )


	'La definicion de los callbacks se hace con la ncls, no tiene sentido aplicar un cb a la ucls'

	if cbname == 'dropData':
		ADDER = nukescripts.drop.addDropDataCallback
	else:
		ADDER  = vars( nuke ).get( 'add' + cbname[0].upper() + cbname[1:] , None )
		assert ADDER , f'Invalid defined callback name -> {cbname}'	


	params = inspect.signature(ADDER).parameters

	if ncls == None or 'nodeClass' not in params:

		ADDER( callback_wrapper( cbname ) )

	else:
		
		ADDER( callback_wrapper( cbname ) , nodeClass = ncls )


	removed = __mod__.cleanup_callbacks()

	# if removed:

	# 	log.debug( f'*cb {ncls} : {cbname} {route}' )

	# else:

	# 	log.debug( f'\n\n\t+cb {ncls} : {cbname} {route}\n' )


def callback_wrapper( cbname  ): # = cbname 

	def nk_generic_callback( *args , **kwargs ):

		return nk.events.generic_callback( cbname , *args , **kwargs )

	return nk_generic_callback


   ###    ########  ########  ##       ##    ## 
  ## ##   ##     ## ##     ## ##        ##  ##  
 ##   ##  ##     ## ##     ## ##         ####   
##     ## ########  ########  ##          ##    
######### ##        ##        ##          ##    
##     ## ##        ##        ##          ##    
##     ## ##        ##        ########    ##    


def apply_callbacks( ucls , umod ):

	cbs = []

	'aplica los callbacks encontrados en contexto a la ucls'	
	for cbname,fun in vars( umod ).items():

		if isinstance( fun , types.FunctionType) and cbname in __mod__.nuke_callbacks():

			route = fun.__module__ , fun.__qualname__
			
			nk.callback.register_callback( cbname , ucls , route )				

			cbs.append( cbname )

	return cbs



 ######   #######  ##       ##       ########  ######  ######## 
##    ## ##     ## ##       ##       ##       ##    ##    ##    
##       ##     ## ##       ##       ##       ##          ##    
##       ##     ## ##       ##       ######   ##          ##    
##       ##     ## ##       ##       ##       ##          ##    
##    ## ##     ## ##       ##       ##       ##    ##    ##    
 ######   #######  ######## ######## ########  ######     ##    


def collect_callbacks( ucls , cbname  ):

	'get callback chain'

	CHAIN = []

	for node_cls in [ None , '*' , ucls ]:
		
		CHAIN += nk.USER_CALLBACKS.get( cbname , {} ).get( node_cls , [] ) 

	if not CHAIN: return None	

	# if len( CHAIN ) > 1:

	# log.debug( f'CHAIN: {ucls} {cbname}:\n\n-> {CHAIN}\n' )

	'resolve callbacks'

	callbacks = []

	for modname , cbname in CHAIN:

		'La recopilacion de callbacks no actualiza el mod'

		umod = sys.modules[ modname ]
		cb = getattr( umod , cbname , None )

		if not cb:

			log.warn( f'Not found callback funcion {cbname} in module {modname}. Revise this, it should be found.' )
			continue

		callbacks.append( cb )

		if cbname == 'knobChanged': # and route.startswith('UserNode.'):

			kname = nuke.thisKnob().name()
			cb = getattr( umod , kname , None )
			if cb: callbacks.append( cb )

	callbacks = [ k for k in callbacks if k ]

	return callbacks



 ######  ##       ########    ###    ##    ## ##     ## ########  
##    ## ##       ##         ## ##   ###   ## ##     ## ##     ## 
##       ##       ##        ##   ##  ####  ## ##     ## ##     ## 
##       ##       ######   ##     ## ## ## ## ##     ## ########  
##       ##       ##       ######### ##  #### ##     ## ##        
##    ## ##       ##       ##     ## ##   ### ##     ## ##        
 ######  ######## ######## ##     ## ##    ##  #######  ##        




'remove duplicates'	

def cleanup_callbacks():

	removed = []

	for cbn , cbs in __mod__.nuke_callbacks().items():

		if cbs and isinstance( cbs , dict ):

			global_matches = [ i for i in cbs.get( '*' , [] ) if i[0].__name__ == 'nk_generic_callback' ]

			for k,v in cbs.items():

				matches = [ i for i in v if i[0].__name__ == 'nk_generic_callback' ]

				if k == '*':

					remove = matches[1:]

				else:

					remove = matches if global_matches else matches[1:]

				removed += [ v.remove( i ) for i in remove ]		

		elif cbs and isinstance( cbs , list ):

			if isinstance( cbs[0] , tuple ):

				matches = [ i for i in cbs if i[0].__name__ == 'nk_generic_callback' ]

			else:

				matches = [ f for f in cbs if f.__name__ == 'nk_generic_callback' ]			


			if matches:

				removed += [ cbs.remove(i) for i in matches[1:] ]					

	return removed









 #######  ########  ######## #### ##     ## #### ######## ######## 
##     ## ##     ##    ##     ##  ###   ###  ##       ##  ##       
##     ## ##     ##    ##     ##  #### ####  ##      ##   ##       
##     ## ########     ##     ##  ## ### ##  ##     ##    ######   
##     ## ##           ##     ##  ##     ##  ##    ##     ##       
##     ## ##           ##     ##  ##     ##  ##   ##      ##       
 #######  ##           ##    #### ##     ## #### ######## ######## 



def disable_knobChanged( timeout ):

	'Temporal disable knobchangeds'

	def thread():

		time.sleep( timeout )

		nuke.knobChangeds.update( nk.KNOBCHANGEDS )

		log.debug( ' [!] Restored knobChangeds' )


	if nuke.knobChangeds:

		nk.KNOBCHANGEDS = nuke.knobChangeds.copy()

		nuke.knobChangeds.clear()

		# log.warn( ' [!] Disabled knobChangeds' )

		mdl.mp.delegated_daemon( 'Disable_KnobChangeds' , thread )		


def filter_knobChanged():

	# if nk.ROOT_OFFLINE:
	# 	return True

	node = nuke.thisNode()

	kname = nuke.thisKnob().name()

	if kname in 'xpos ypos selected'.split():

		if len( node.parent().selectedNodes() ) > 2:

			nk.callback.disable_knobChanged( 1 )
			return True	

	if kname in 'xpos ypos'.split():

		if not mdl.clock.elapsed( .5 ):
			return True

	return False






##    ## ##    ##     ######  ########   ######  
###   ## ##   ##     ##    ## ##     ## ##    ## 
####  ## ##  ##      ##       ##     ## ##       
## ## ## #####       ##       ########   ######  
##  #### ##  ##      ##       ##     ##       ## 
##   ### ##   ##     ##    ## ##     ## ##    ## 
##    ## ##    ##     ######  ########   ######  




def nuke_callbacks():

	'Return all the available callback types defined in nuke'

	cbs = {}

	for att,val in vars( nuke.callbacks).items():

		if att.startswith('__'): continue

		if isinstance( val , dict ):

			if att.startswith('_'): att = att[1:]

			if att == 'renderProgresses': att = 'renderProgresss'

			att = att[:-1]

			cbs[ att ] = val

		elif isinstance( val , list ):

			att = att[:-1]

			cbs[ att ] = val			


	cbs['defaultColorspaceMapper'] = nuke.colorspaces.defaultLUTMappers  #dict

	cbs['dropData'] = nukescripts.drop._gDropDataCallbacks # list		

	return cbs