	


'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys

import mdl
import nuke
import nk

import pprint
import inspect
import types
import re

import tomllib

from contextlib import contextmanager


# shortcutContext = 2 

MENU_NAMES = [ 'Nuke','Properties','Animation','Viewer','Node Graph' ] # , 'Windows' ,'Axis'

TOOLBAR_NAMES = [ 'Nodes' ]


ITEM_KEYWORD_ARGS = [ 'shortcut' , 'icon' , 'tooltip' , 'index' , 'readonly' , 'shortcutContext' , 'tag', 'tagTarget', 'node' ]  # 'name' , 'command' ,

MENU_KEYWORD_ARGS = [ 'name' , 'icon' , 'tooltip' , 'index' ] 


ACTIVE_ROUTE = []

ACTIVE_PLUGIN = [] 


SHORTCUTS = {}



def __call__( self , route , **kwargs ):

	return __mod__.command_decorator( route , **kwargs )


__mod__ = mdl.uberModule()









 ######     ###    ##       ##       
##    ##   ## ##   ##       ##       
##        ##   ##  ##       ##       
##       ##     ## ##       ##       
##       ######### ##       ##       
##    ## ##     ## ##       ##       
 ######  ##     ## ######## ######## 



def command_decorator( route , **kwargs ):


	'Decorador para convertir una funcion en comando' 'TODO' 'revisar que esta funcion funciona en todos los contextos'

	def deco( fun , route = route , kwargs = kwargs ):
		
		if not nuke.GUI:
			return fun

		def launcher( fun = fun  ):
			
			'revisar esto, revisar con funciones anidadas'

			mod = inspect.getmodule( fun )

			msg = f'{route} -> {mod.__name__}.{fun.__name__}()'

			def invoke( route = '' , shortcut = '' ):

				if mod:
					
					log.info( f' @cmd: >> {msg}' )
					res = getattr( mod , fun.__name__ )()

				else:
					
					log.info( f' @cmd: (static) >> {msg}' )
					res = fun()

				log.info( f' @cmd: << {msg}' )

				return res


			return invoke


		# sep = False
		# if route.endswith('_'):
		# 	'remove last char'
		# 	route = route[:-1]
		# 	sep = True

		if route.endswith('/'):
			route = '%s/%s' % ( route[:-1] , fun.__name__ )

		__mod__.add_command( route , launcher() , **kwargs )

		# if sep:

		# 	__mod__.add_separator( route.rsplit('/',1)[0] )

		return fun

	return deco



 ######  ########    ###    ########  ######## ##     ## ########  
##    ##    ##      ## ##   ##     ##    ##    ##     ## ##     ## 
##          ##     ##   ##  ##     ##    ##    ##     ## ##     ## 
 ######     ##    ##     ## ########     ##    ##     ## ########  
      ##    ##    ######### ##   ##      ##    ##     ## ##        
##    ##    ##    ##     ## ##    ##     ##    ##     ## ##        
 ######     ##    ##     ## ##     ##    ##     #######  ##        



def register_plugins( root , recursive = True ):

	root = mdl.shell( root , delegated = 1 ).mkdir()

	for P,D,F in root.walk():

		D[:] = [ d for d in sorted(D) if not d.startswith('.') ]

		gizmos = [ f for f in F if f.endswith('.gizmo') ]

		if gizmos and P not in nuke.pluginPath():

			nk.PLUGIN_PATHS.append( P )

		if not recursive: break



def build_commands( root , menu = '' , recursive = True ):

	'Scan command files and create associated nuke commands'
	
	root = mdl.shell( root , delegated = 1 ).mkdir()

	if root not in nk.CMD_ROOTS:

		nk.CMD_ROOTS.append( root )

	routes = []

	for P,D,F in root.walk():	
		
		if P.endswith( '/ToolSets' ):
			continue

		'avoid files into -Menus- folder'		
		if P == root and not menu:
			continue

		D[:] = [ d for d in sorted(D) if not d.startswith('.') ]
		
		F[:] = [ f for f in F if P(f).tagext() in '.cmd.py .gizmo .nk .live.nk'.split() ]


		tagroots = sorted( set( [ P(f).tagroot() for f in sorted(F) ] ))

		[ nk.cmd.build_command( tagroot , root , menu ) for tagroot in tagroots ]

		if not recursive: break	




   ###    ########  ########  
  ## ##   ##     ## ##     ## 
 ##   ##  ##     ## ##     ## 
##     ## ##     ## ##     ## 
######### ##     ## ##     ## 
##     ## ##     ## ##     ## 
##     ## ########  ########  


@contextmanager
def route( route  ):

	__mod__.ACTIVE_ROUTE.append( route )

	try:
		yield route

	finally:

		__mod__.ACTIVE_ROUTE.pop()


#  addCommand(name, command, shortcut, icon, tooltip, index, readonly, shortcutContext, tag, tagTarget, node)



def add_menu( route , **params ):


	if __mod__.ACTIVE_ROUTE:
		active  = __mod__.ACTIVE_ROUTE[-1]
		route = f'{active}/{route}'

	toolbar,tail = route.split( '/' , 1 )

	tb = nuke.toolbar( toolbar )

	m = tb.addMenu( tail , **params )

	# log.debug( f'+menu {route} {params}' )

	return m




def add_command( route , cmd , **params ):

	if __mod__.ACTIVE_ROUTE:
		active  = __mod__.ACTIVE_ROUTE[-1]
		route = f'{active}/{route}'

	if not '/' in route:
		route = f'Nuke/orphan/{route}'

	toolbar,sep,tail = route.partition( '/' )
	
	menu,sep,label = tail.rpartition('/')

	tb = nuke.toolbar( toolbar )
	m = tb.addMenu( menu ) if menu else tb

	c = m.addCommand( label , cmd , **params )	

	# log.debug( f'+cmd {route} {params}' ) # 

	shortcut = c.shortcut()

	if shortcut in __mod__.shortcuts():

		log.warn( f' ! Shortcut override {c.name()} -> {shortcut}' )

	return c


def add_separator( route = '' , **params ):

	if __mod__.ACTIVE_ROUTE:
		active  = __mod__.ACTIVE_ROUTE[-1]
		route = f'{active}/{route}' if route else active
	

	if '/' in route:
		toolbar,tail = route.split( '/' , 1 )
		m = nuke.toolbar( toolbar ).menu( tail )

	else:
		m = nuke.toolbar( route )

	s = m.addSeparator( **params )

	# log.debug( f'+sep {route} {params}' )

	return s





########  ##     ## #### ##       ########  
##     ## ##     ##  ##  ##       ##     ## 
##     ## ##     ##  ##  ##       ##     ## 
########  ##     ##  ##  ##       ##     ## 
##     ## ##     ##  ##  ##       ##     ## 
##     ## ##     ##  ##  ##       ##     ## 
########   #######  #### ######## ########  


DEFAULT_CMD_CODE = '''
#command

import logging
log = logging.getLogger(__name__)

import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = '' ):
	pass

'''


def build_command( tagroot , root  , menu = '' ):

	'Solo pasa por aqui cuando se define root ( en la carga de plugins ). Ni call ni context pasan'


	cmd_path   = tagroot + '.cmd.py'

	nk_path    = tagroot + '.nk'
	gizmo_path = tagroot + '.gizmo'
	live_path  = tagroot + '.live.nk'


	'autocreate .cmd.py file'
	if not cmd_path.isfile() or cmd_path.size() == 0:
		
		log.info( 'Creating command file for %s' % cmd_path )
		with cmd_path.w() as f:
			f.write( __mod__.DEFAULT_CMD_CODE )	


	'process menu route'
	menu_route  = cmd_path.parent().relpath( root )
	if menu_route == '.': menu_route = None

	menu_route = '/'.join( [ i for i in ( menu , menu_route ) if i ] ).replace( '//' , ' /' )


	menu_file = tagroot.parent()('__menu__.py')

	if menu_file.isfile():

		ctx = tomllib.loads( menu_file.read()  )

		nk.cmd.add_menu( menu_route , **ctx )




	'user module'

	umod = mdl.userModule( cmd_path , __root__ = root , __route__ = menu_route )

	'invoker'

	invoker = getattr( umod , 'invoke' , lambda: None )
	args, params = mdl.signature( invoker )
	label = params.pop( 'route' , None ) or cmd_path.name().split('.')[0]


	'commands in toolbar'
	if menu_route == 'Nuke':

		label = f'> {label}'
		params.setdefault( 'icon' , None )


	cmd_route = f'{menu_route}/{label}'



	cond = nk_path.isfile() if mdl.DEVMODE else nk_path.isfile() and not gizmo_path.isfile()

	if cond:

		__mod__.file_command( nk_path , cmd_route , params , 'Group.png' )

	if gizmo_path.isfile():

		__mod__.file_command( gizmo_path , cmd_route , params , 'Precomp.png' )
	
	cond = live_path.isfile() if mdl.DEVMODE else live_path.isfile() and not gizmo_path.isfile()

	if cond:

		__mod__.file_command( live_path , cmd_route , params , 'PostageStamp.png' )


	if all( [not nk_path.isfile() , not gizmo_path.isfile() , not live_path.isfile()] ) :

		__mod__.file_command( cmd_path , cmd_route , params , 'GeoPython_3D.png' )


	return umod


def file_command( path , cmd_route , params , icon ):

	cmd_params = params.copy()
	cmd_params.setdefault( 'icon' , icon )

	tagext = path.tagext()

	route = cmd_route if tagext == '.cmd.py' else cmd_route + f' ({tagext})'

	__mod__.add_command( route , lambda: __mod__.invoke_command( path )  , **cmd_params )	






#### ##    ## ##     ##  #######  ##    ## ######## 
 ##  ###   ## ##     ## ##     ## ##   ##  ##       
 ##  ####  ## ##     ## ##     ## ##  ##   ##       
 ##  ## ## ## ##     ## ##     ## #####    ######   
 ##  ##  ####  ##   ##  ##     ## ##  ##   ##       
 ##  ##   ###   ## ##   ##     ## ##   ##  ##       
#### ##    ##    ###     #######  ##    ## ######## 



@contextmanager
def active_plugin( mod ):

	__mod__.ACTIVE_PLUGIN.append( mod.__name__ )

	try:
		yield

	finally:

		__mod__.ACTIVE_PLUGIN.pop()





def invoke_command( path ):

	'el comando llama a esta funcion con el string  nk.cmd.cmd_call( $PATH )'

	path = mdl.shell( path )

	cmd_path = path.tagroot() + '.cmd.py' 
	
	tag = cmd_path.basename()

	mod = sys.modules.get( tag , None )

	log.info( f' cmd: >> {mod.__name__}' )

	# assert mod.__file__ == cmd_path , nuke.warning( f'Command module {tag} not found!' )

	if not mod:
		nuke.message( f'Command module {tag} not found!' )
		return

	if mod.__file__ != cmd_path:

		nuke.message( f'Command module {tag} override: \n{mod.__file__}\n{cmd_path}' ) 
		return	


	log.info( f' cmd: >> {mod.__name__}' )
	
	with __mod__.active_plugin( mod ):

		with nuke.lastHitGroup():

			match path.tagext():

				case '.live.nk':

					n = nuke.nodes.LiveGroup( name = path.tagname() )

					n["published"].fromScript("1")

					n["file"].setValue( path )

					n.reload()

				case '.nk':

					n = nuke.loadToolset( path  )

					print( n.name() )

				case '.gizmo':

					n = nuke.createNode( path.name() )

					log.debug( f' Created gizmo of {n.filename()}' )

				case _:

					log.warn( f' Unknown command: {path.basename()}' )


		if ( invoke := getattr( mod , 'invoke' , None ) ): invoke()


	log.info( f' cmd: << {mod.__name__}\n' )









 ######  ##     ##  #######  ########  ########  ######  ##     ## ########  ######  
##    ## ##     ## ##     ## ##     ##    ##    ##    ## ##     ##    ##    ##    ## 
##       ##     ## ##     ## ##     ##    ##    ##       ##     ##    ##    ##       
 ######  ######### ##     ## ########     ##    ##       ##     ##    ##     ######  
      ## ##     ## ##     ## ##   ##      ##    ##       ##     ##    ##          ## 
##    ## ##     ## ##     ## ##    ##     ##    ##    ## ##     ##    ##    ##    ## 
 ######  ##     ##  #######  ##     ##    ##     ######   #######     ##     ######  



def shortcuts():

	MENUS = [ 'Nuke','Properties','Animation','Viewer','Node Graph' ,'Nodes' , 'Windows' ,'Axis' ] 

	SHORTCUTS = {}

	def list_menu( m ):

		menu = nuke.menu( m ) if isinstance(m,str) else m

		if menu:

			for item in menu.items():

				if hasattr( item , 'items' ):

					list_menu( item )

				else:

					sc = item.shortcut()

					if sc:

						SHORTCUTS[ sc.lower() ] = item.name()

						# log.debug( f'{sc} {item.name()}' )


	[ list_menu( m ) for m in MENUS ]

	return SHORTCUTS





