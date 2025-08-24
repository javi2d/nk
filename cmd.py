

'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys
import mdl
import nuke
import pprint
import inspect


TOOLBAR_NAMES  = [ 'Nuke','Window','Nodes','Properties','Animation','Viewer','Node Graph','Axis']

ITEM_KEYWORD_ARGS = [ 'name' , 'command' , 'shortcut' , 'icon' , 'tooltip' , 'index' , 'readonly' , 'shortcutContext' ] 
MENU_KEYWORD_ARGS = [ 'name' , 'icon' , 'tooltip' , 'index' ] 


COMMANDS = {}

LAST_INVOKE = None

MODULES = {}


import __main__



def __call__( self , route , delegated = 0 , **kwargs ):

	return __mod__.command( route , delegated = 1 , **kwargs )



__mod__ = mdl.uber.uberModule()



'decorator'
def command( route , delegated = 0 , **kwargs ):

	'Decorador para convertir una funcion en comando'

	'TODO'

	'Revisar esta funcion, debe funcionar en cualquier modulo regular, uber y los ejecutados por shell'

	mod = mdl.uber.module( 1 + delegated )  # 

	def deco( fun , mod = mod ):
		
		toolbar,tail = route.split('/',1)

		if tail.endswith('/'):
			tail = '%s/%s' % ( tail[:-1] , fun_name )

		def launcher( mod = mod , fun = fun  ):
			
			mod  = getattr( mod , '__mod__' , mod )

			def invoke():

				return getattr( mod , fun.__name__ )()

			return invoke

		nuke.toolbar( toolbar ).addCommand( tail , launcher() , **kwargs )			

		return fun

	return deco




def context():
	
	'context of .cmd.py file next to gizmo'

	node = nuke.thisNode()
	
	if node and hasattr( node , 'filename' ):
		
		path = nuke.thisNode().filename()

		fsh = mdl.shell( path )

		assert fsh.exists() , 'No such file %r for nk.cmd.context()' % path

		return __mod__.python_module( fsh )











# def add_plugins( path , recursive = False ):

# 	'Include path as container of plugins and menu commands'
# 	'Se hace en la fase init'
# 	'Se escanea la estructura y se incluyen los subdirs en el plugin add path'
	
# 	path = mdl.shell( path , delegated = 1 )
	
# 	assert path.isdir() , 'No such folder %s' % path

# 	for P,D,F in path.walk():

# 		if P('*.gizmo').glob() or P('*.png').glob(): 
# 			nuke.pluginAddPath( P )

# 		if not recursive: break

# 		D[:] = [ d for d in D if not d.startswith('__') ] 	




def add_separator( route , **kwargs ):

	toolbar,tail = route.split( '/' , 1 )
	return nuke.toolbar( toolbar ).menu( tail ).addSeparator( **kwargs )


def add_menu( route , **kwargs ):

	toolbar,tail = route.split( '/' , 1 )
	return nuke.toolbar( toolbar ).addMenu( tail , **kwargs )


def add_command( route , cmd , **kwargs ):

	toolbar,tail = route.split( '/' , 1 )
	return nuke.toolbar( toolbar ).addCommand( tail , cmd , **kwargs )



'El protocolo de carga implica dos pasos:'
'1. Escaneo y registro de los comandos, cuando hay gizmos se agrega al plugin search path'
'2. Construccion de los comandos en base a los registrados en la fase de scan'


def load_commands( root_folder , menu = '' ):

	'scan menuitems and store in COMMANDS'

	root = mdl.shell( root_folder )

	assert root.isdir() , f'\n\n!!! No such folder {root}\n'

	# if not menu:
	# 	'autocrea los directorios de los toolbars'
	# 	for D in TOOLBAR_NAMES:
	# 		root( D ).mkdir()


	routes = []


	for P,D,F in root.walk():	
		
		D[:] = [ d for d in D if not d.startswith('.') ]
		if P == root and not menu: continue



		'.nk .gizmo .py .png'

		# if P('*.gizmo').glob() or P('*.png').glob(): 
		
		nuke.pluginAddPath( P )

		F = [ fname for fname in F if fname.split('.')[-1] in ['nk','gizmo','py'] ]
		
		names  = sorted( set( [ fname.partition('.')[0] for fname in F ] ) ) 

		for name in sorted( names ):

			path = P( name + '.cmd.py' )
			
			mod = __mod__.python_module( path )

			kwargs = getattr( mod , 'kwargs' , {} )
			kwargs.setdefault( 'shortcutContext' , 2 )

			label = kwargs.get( 'label' , None )

			kwargs = { k:v for k,v in kwargs.items() if k in ITEM_KEYWORD_ARGS }

			label = label or path.basename()

			route  = path.parent().relpath( root )

			if route == '.': route = None

			route = '/'.join( [ i for i in (menu,route,label) if i ] )

			route = route.replace( '//' , ' /' )

			'build command'

			cmd = "%s.invoke('%s')" % ( __mod__.__name__ , path )

			__mod__.add_command( route , cmd , **kwargs ) 






DEFAULT_CODE = '''

kwargs = { 
	
	'label'    : '',
	'shortcut' : '',

}

import nuke

def invoke():
	pass

'''


def python_module( any_path ):

	any_path = mdl.shell( any_path, delegated = 1 )

	exts = [ '.cmd.py','.cmd.pyc','.cmd.pyo']

	default = any_path.tagroot() + '.cmd.py'

	for ext in exts:
		path = any_path.tagroot() + ext
		if path.exists():
			break
		else:
			path = default


	'Autocreate .py file'			
	if path.ext() == '.py' and ( not path.exists() or path.size() == 0 ) :

		log.info( 'Creating plugin python file for %s' % any_path )

		with path.w() as f:
			
			f.write( __mod__.DEFAULT_CODE )


	'mod'

	if mdl.DEVMODE:

		mod = path.module_eval() #( update = mdl.DEVMODE )
	
	else:

		mod = path.module()


	__mod__.MODULES[ path.tagroot() ] = mod

	return mod



# def repeat_last_invoke():

# 	path = __mod__.LAST_INVOKE

# 	if path:
# 		__mod__.invoke( path )

# 	else:
# 		print('INFO: No last invoked command')



def invoke( path ):



	path = mdl.shell( path )

	log.info( '\n\n\t>> cmd -> %s\n' % path.basename() )
	
	mod = __mod__.python_module( path )

	gizmo = path.tagroot() + '.gizmo'

	if gizmo.exists():
		n = nuke.createNode( gizmo.basename() ) #gizmo.basename()

	script = path.tagroot() + '.nk'

	if script.exists():

		try:
			group = nuke.createNode('Group')
			nodes = []
			group.run( lambda : nuke.scriptReadFile( script )  )
		except:
			raise		
		finally:
			nodes = group.nodes()
			group.expand()	
			( n.setSelected( True ) for n in nodes )	


	# mod.invoke()
	
	getattr( mod , 'invoke' , lambda : None )()

	log.info( '\n\n\t<< cmd -> %s\n' % path.basename() )

	# __mod__.LAST_INVOKE = path


