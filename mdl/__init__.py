


import logging
log = logging.getLogger( __name__ )


import inspect
import sys
import os
import time
import types

import importlib
from contextlib import contextmanager

import __main__



ACCESS_TIME = {}

ACCESS_TIMEOUT = 1

CODE_CACHE = {}


DEVMODE = False



__mod__ = __main__.mdl = sys.modules['mdl'] = inspect.getmodule( sys._getframe( 0 ) )




##     ## ########  ######## ########  ##     ##  #######  ########  
##     ## ##     ## ##       ##     ## ###   ### ##     ## ##     ## 
##     ## ##     ## ##       ##     ## #### #### ##     ## ##     ## 
##     ## ########  ######   ########  ## ### ## ##     ## ##     ## 
##     ## ##     ## ##       ##   ##   ##     ## ##     ## ##     ## 
##     ## ##     ## ##       ##    ##  ##     ## ##     ## ##     ## 
 #######  ########  ######## ##     ## ##     ##  #######  ########  


class UberModuleBase( types.ModuleType ):
	pass


def uberModule():

	'Solo ocurre una vez por modulo'
	'Convert a module into a reloadable module class'

	module = inspect.getmodule( sys._getframe( 1 ) )

	# if not os.path.isfile( __file__ ):
	# 	log.debug( f'Non interactive module -> {module}' )
	# 	return module

	'revisar atts duplicados aqui, hacer raise '

	if isinstance( module , UberModuleBase ): 	
		return module


	class UberModule( UberModuleBase ):

		__file__ = module.__file__ #.replace('\\','/')

		__mtime__ = os.path.getmtime( module.__file__ ) if os.path.isfile( module.__file__ ) else 0

		__module__ = module


		@property
		def __dict__(self):

			# cls_dict = vars( self )

			mod_dict = vars( module )

			# mod_dict.update( cls_dict )

			return mod_dict


		def __new__( cls , name ):
			
			for k,v in vars( module ).items():

				# if __name__ == module.__name__ and k == 'uberModule':
				# 	continue

				if inspect.ismodule(v):
					continue
				else:
					setattr( cls , k , v )

			self = super().__new__(cls)

			return self


		def __getattribute__( self , att ):

			'Todos los lookups de atributos pasan por aqui'

			if __mod__.DEVMODE:
				__mod__.module_update( module )

			value = super().__getattribute__( att )
			
			return value


		def __getattr__( self , att ):

			'Los atributos no presentes en UberModule se buscan en el modulo base'
			value = getattr( module , att )
			return value

		def __dir__( self ):
			return dir( module )



	umod = sys.modules[ module.__name__ ] = UberModule( module.__name__ )

	# if ext_module:

	# 	log.debug( '+uberModule (ext) ~ %s' % module.__name__  )

	# else:

	# 	log.debug( '+uberModule ~ %s' % module.__name__  )

	return umod












##     ##  ######  ######## ########  ##     ##  #######  ########  
##     ## ##    ## ##       ##     ## ###   ### ##     ## ##     ## 
##     ## ##       ##       ##     ## #### #### ##     ## ##     ## 
##     ##  ######  ######   ########  ## ### ## ##     ## ##     ## 
##     ##       ## ##       ##   ##   ##     ## ##     ## ##     ## 
##     ## ##    ## ##       ##    ##  ##     ## ##     ## ##     ## 
 #######   ######  ######## ##     ## ##     ##  #######  ########  


def module_info( mod ):

	path = mdl.shell( mod.__file__ )

	ubermod = mod.__mod__ , id( mod.__mod__ )

	# qname = getattr( mod , '__qualname__' , name )

	path_mod = sys.modules.get( path.basename() ) , id( sys.modules.get( path.basename() ) )

	name_mod = sys.modules.get( mod.__name__  ) , id( sys.modules.get( mod.__name__  ) )

	# qname_mod = sys.modules.get( qname )

	mdl.debug()





def userModule( path , **kwargs ): # , persistent = True

	'modulo configurable'

	path = __mod__.shell( path , delegated = 1 )

	mod = types.ModuleType( path.basename() )

	if ( cur_mod := sys.modules.get(mod.__name__) ) and cur_mod.__file__ != path:
		
		log.warn( f'\n\n\t\t[  USER MODULE OVERRIDE {path.basename()} ]\n\n\told {cur_mod.__file__}\n\tnew {path}\n' )

	mod.__mod__  = mod
	mod.__file__ = path

	vars( mod ).update( kwargs )

	sys.modules[ mod.__name__ ] = mod

	__mod__.module_exec( mod )	

	'hay que devolver esto para que devuelva el ubermodulo o el modulo en caso de no ser ubermodulo'

	return sys.modules[ mod.__name__ ]


	# __mod__.module_info( mod )

	# return sys.modules[ name ]






##     ## ########  ######## ########   ######  ##        ######  
##     ## ##     ## ##       ##     ## ##    ## ##       ##    ## 
##     ## ##     ## ##       ##     ## ##       ##       ##       
##     ## ########  ######   ########  ##       ##        ######  
##     ## ##     ## ##       ##   ##   ##       ##             ## 
##     ## ##     ## ##       ##    ##  ##    ## ##       ##    ## 
 #######  ########  ######## ##     ##  ######  ########  ######  


class UberClass:

	def __getattribute__( self , att ):

		cls = type(self)

		uber_mod = inspect.getmodule( cls )

		'aqui se recarga la definicion de clase'
		uber_cls =  getattr( uber_mod , cls.__name__ ) 
		
		new_value = getattr( uber_cls , att , None ) 
		cur_value = getattr( cls , att , None )
		
		new_raw = uber_cls.__dict__.get(att)
		# cur_raw = cls.__dict__.get(att)

		if cur_value:
			
			if inspect.isfunction( new_value ):

				cur_value.__code__ = new_value.__code__
				cur_value.__defaults__ = new_value.__defaults__
				cur_value.__kwdefaults__ = new_value.__kwdefaults__

			elif isinstance( new_value, property ):
				setattr( cls, att, new_value)

			elif isinstance( new_raw, classmethod ):
				setattr( cls, att, new_raw )

			elif isinstance( new_value, staticmethod ):
				setattr( cls, att, new_value )

			elif inspect.ismethoddescriptor( new_value ):
				pass

			elif inspect.isbuiltin(new_value):
				pass

			else:

				log.debug( f' UberClass -> Uncatch Type : {att} : {type( new_value )}')

		elif new_value:

			setattr( cls , att , new_value  )

		return super().__getattribute__(att)





######## ##     ##    ###    ##       
##       ##     ##   ## ##   ##       
##       ##     ##  ##   ##  ##       
######   ##     ## ##     ## ##       
##        ##   ##  ######### ##       
##         ## ##   ##     ## ##       
########    ###    ##     ## ######## 






def module_changed( module ):

	last_check = time.time() - __mod__.ACCESS_TIME.setdefault( module.__file__ , 0 )

	if last_check < __mod__.ACCESS_TIMEOUT:
		return False 

	__mod__.ACCESS_TIME[ module.__file__ ] = time.time()

	cur_mtime = os.path.getmtime( module.__file__ )
	old_mtime = vars( module ).setdefault( '__mtime__' ,  cur_mtime  )
	
	changed = old_mtime != cur_mtime

	return changed


def module_update( module ):

	changed = __mod__.module_changed( module )

	if changed:

		module = __mod__.module_exec( module )

	return module



def module_code( module ):

	old_mtime , code = __mod__.CODE_CACHE.get( module.__file__ , ( 0 , None ) )

	cur_mtime = os.path.getmtime( module.__file__ )

	if cur_mtime == old_mtime:
		return code

	code = compile( open( module.__file__ , 'r' ).read() , module.__file__ , 'exec'  )

	if old_mtime:

		log.debug( f' compile code -> {module.__file__}')		

	__mod__.CODE_CACHE[ module.__file__  ] = ( cur_mtime , code )

	return code



EVAL_CHAIN = []

def module_exec( module ): # , locals = None

	if module in __mod__.EVAL_CHAIN:
		return module

	__mod__.EVAL_CHAIN.append( module )

	try:

		'nuevo'
			
		code = __mod__.module_code( module )

		ctx = vars( module )

		'cleanup, only functions'

		# cleanup = [ k for k,v in ctx.items() if not k.startswith('__') and inspect.isfunction( v ) ] 

		cleanup = [ k for k,v in ctx.items() if inspect.isfunction( v ) ] 

		[ ctx.pop(k) for k in cleanup ]

		exec( code , ctx )

		module.__mtime__ = os.path.getmtime( module.__file__ )

		return module

	finally:
	
		__mod__.EVAL_CHAIN.pop()	







 ######  ####  ######   ##    ##    ###    ######## ##     ## ########  ######## 
##    ##  ##  ##    ##  ###   ##   ## ##      ##    ##     ## ##     ## ##       
##        ##  ##        ####  ##  ##   ##     ##    ##     ## ##     ## ##       
 ######   ##  ##   #### ## ## ## ##     ##    ##    ##     ## ########  ######   
      ##  ##  ##    ##  ##  #### #########    ##    ##     ## ##   ##   ##       
##    ##  ##  ##    ##  ##   ### ##     ##    ##    ##     ## ##    ##  ##       
 ######  ####  ######   ##    ## ##     ##    ##     #######  ##     ## ######## 


def signature( func ):

	sig = inspect.signature( func )

	args = [ k for k,p in sig.parameters.items() if p.default == sig.empty ]

	kwargs = { k : p.default for k,p in sig.parameters.items() if k not in args }	

	return args,kwargs




########  ######## ##     ## ##     ##  #######  ########  ######## 
##     ## ##       ##     ## ###   ### ##     ## ##     ## ##       
##     ## ##       ##     ## #### #### ##     ## ##     ## ##       
##     ## ######   ##     ## ## ### ## ##     ## ##     ## ######   
##     ## ##        ##   ##  ##     ## ##     ## ##     ## ##       
##     ## ##         ## ##   ##     ## ##     ## ##     ## ##       
########  ########    ###    ##     ##  #######  ########  ######## 



def autocall( *args , **kwargs ):

	def autocall_wrapper( fun ):

		fun( *args , **kwargs )

		return fun

	return autocall_wrapper



@autocall( getattr( __main__ , 'MDL_DEVMODE' , False ) )
def set_devmode( value ):

	logger = logging.getLogger()

	level = logging.DEBUG if value else logging.INFO

	logger.setLevel( level )
	
	if value: # DEBUG MODE

		msg = '%(relativeCreated)d [%(levelname)s] %(name)s.%(funcName)s : %(message)s' # %(asctime)s @%(lineno)d|

	else:

		msg = '%(relativeCreated)d [%(levelname)s] %(asctime)s: %(message)s'

	formatter = logging.Formatter(

			fmt = msg ,
			datefmt = "%H:%M:%S",
		
		)

	handler = logging.StreamHandler( sys.__stdout__ )
	handler.setFormatter(formatter)

	logging.basicConfig(level=level, handlers=[handler], force=True)

	__mod__.DEVMODE = bool( value )
	
	log.info( f' mdl.DEVMODE -> {__mod__.DEVMODE}' )






#### ##     ## ########   #######  ########  ########  ######  
 ##  ###   ### ##     ## ##     ## ##     ##    ##    ##    ## 
 ##  #### #### ##     ## ##     ## ##     ##    ##    ##       
 ##  ## ### ## ########  ##     ## ########     ##     ######  
 ##  ##     ## ##        ##     ## ##   ##      ##          ## 
 ##  ##     ## ##        ##     ## ##    ##     ##    ##    ## 
#### ##     ## ##         #######  ##     ##    ##     ######  



from . import (
	
	clock,
	data,
	debug,
	mp,
	shell,

	 )
