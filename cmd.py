

'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys
import mdl
import nuke
import pprint
import inspect

import nk


TOOLBAR_NAMES  = [ 'Nuke','Window','Nodes','Properties','Animation','Viewer','Node Graph','Axis']

ITEM_KEYWORD_ARGS = ['shortcut' , 'icon' , 'tooltip' , 'index' , 'readonly' , 'shortcutContext' 'tag', 'tagTarget', 'node']  # 'name' , 'command' ,
MENU_KEYWORD_ARGS = [ 'name' , 'icon' , 'tooltip' , 'index' ] 


COMMANDS = []

LAST_INVOKE = None

MODULES = {}


import __main__



def __call__( self , route , delegated = 0 , **kwargs ):

	return __mod__.command( route , delegated = 1 , **kwargs )



__mod__ = mdl.uber.uberModule()



'decorator'
def command( route , delegated = 0 , **kwargs ):

	'Decorador para convertir una funcion en comando' 'TODO' 'revisar que esta funcion funciona en todos los contextos'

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



##        #######     ###    ########  
##       ##     ##   ## ##   ##     ## 
##       ##     ##  ##   ##  ##     ## 
##       ##     ## ##     ## ##     ## 
##       ##     ## ######### ##     ## 
##       ##     ## ##     ## ##     ## 
########  #######  ##     ## ########  



DEFAULT_CODE = '''
import nuke
import mdl
import nk

params = { 
	
	'name'     : '',
	'shortcut' : '',
	'tooltip'  : '',

}

def invoke():
	pass

'''




def load_commands( root_folder , menu = '' ):

	'scan menuitems and store in COMMANDS'

	root = mdl.shell( root_folder , delegated = 1 )

	assert root.isdir() , f'\n\n!!! No such folder {root}\n'

	routes = []

	for P,D,F in root.walk():	
		
		D[:] = [ d for d in D if not d.startswith('.') ]
		if P == root and not menu: continue

		nuke.pluginAddPath( P )

		F = [ fname for fname in F if fname.split('.')[-1] in ['nk','gizmo','py'] ]
		
		bnames  = sorted( set( [ fname.partition('.')[0] for fname in F ] ) ) 

		for bname in sorted( bnames ):

			path = P( bname + '.cmd.py' )
			mod = __mod__.python_module( path )

			params = getattr( mod , 'params' , {} )

			if not isinstance( params , dict ):
				log.warn( f'Incorrect type for <params> variable (should be dict) at {path}' )
				params = {}

			if not hasattr( mod , 'invoke' ):
				setattr( mod , 'invoke' , lambda: None )

			params.setdefault( 'shortcutContext' , 2 )
			
			name = params.get( 'name' , '' ) or path.basename()

			params = { k:v for k,v in params.items() if k in ITEM_KEYWORD_ARGS }

			route  = path.parent().relpath( root )

			if route == '.': route = None

			route = '/'.join( [ i for i in ( menu,route,name ) if i ] )

			route = route.replace( '//' , ' /' )

			'build command'

			cmd = "%s.invoke('%s')" % ( __mod__.__name__ , path )

			__mod__.COMMANDS.append( ( route , path ) )

			__mod__.add_command( route , cmd , **params ) 





def cleanup_commands():

	log.info( f'Command Cleanup x{len(__mod__.COMMANDS)}' )

	while __mod__.COMMANDS:

		route,path  = __mod__.COMMANDS.pop()

		'no borra los que están a nivel del menu'

		toolbar,tail = route.split( '/' , 1 )

		menu,sep,cmd = tail.partition('/')

		tb = nuke.toolbar( toolbar )

		# mdl.debug()

		if sep:

			m = tb.findItem( menu )

		else:

			m = tb
			cmd = menu

		if m:

			m.removeItem( cmd )





def add_separator( route , **kwargs ):

	toolbar,tail = route.split( '/' , 1 )
	return nuke.toolbar( toolbar ).menu( tail ).addSeparator( **kwargs )


def add_menu( route , **kwargs ):

	toolbar,tail = route.split( '/' , 1 )
	return nuke.toolbar( toolbar ).addMenu( tail , **kwargs )


def add_command( route , cmd , **kwargs ):

	toolbar,tail = route.split( '/' , 1 )
	return nuke.toolbar( toolbar ).addCommand( tail , cmd , **kwargs )






# icon = 'flagship.png'
# tooltip = ''

# index = -1
# readonly = False 
# shortcutContext = 2  # 0==Window, 1=Application, 2=DAG






 ######   #######  ##    ## ######## ######## ##     ## ######## 
##    ## ##     ## ###   ##    ##    ##        ##   ##     ##    
##       ##     ## ####  ##    ##    ##         ## ##      ##    
##       ##     ## ## ## ##    ##    ######      ###       ##    
##       ##     ## ##  ####    ##    ##         ## ##      ##    
##    ## ##     ## ##   ###    ##    ##        ##   ##     ##    
 ######   #######  ##    ##    ##    ######## ##     ##    ##    


def context():
	
	'context of .cmd.py file next to gizmo'

	node = nuke.thisNode()
	
	if node and hasattr( node , 'filename' ):
		
		path = nuke.thisNode().filename()

		fsh = mdl.shell( path )

		assert fsh.exists() , 'No such file %r for nk.cmd.context()' % path

		return __mod__.python_module( fsh )


def find_all_menus():
	pass


def find_menu():
	pass


def find_cmd():

	print( __mod__.COMMANDS )








#### ##    ## ##     ##  #######  ##    ## ######## 
 ##  ###   ## ##     ## ##     ## ##   ##  ##       
 ##  ####  ## ##     ## ##     ## ##  ##   ##       
 ##  ## ## ## ##     ## ##     ## #####    ######   
 ##  ##  ####  ##   ##  ##     ## ##  ##   ##       
 ##  ##   ###   ## ##   ##     ## ##   ##  ##       
#### ##    ##    ###     #######  ##    ## ######## 




def invoke( path ):

	path = mdl.shell( path )

	if not path.exists():

		log.warn( ' cmd: >> No such file: %s' % path )
		return


	log.info( ' cmd: >> %s' % path.basename() )
	
	mod = __mod__.python_module( path )

	nk_gizmo = path.tagroot() + '.gizmo'

	nk_gizmo = nk_gizmo if nk_gizmo.exists() else None

	nk_script = path.tagroot() + '.nk'

	nk_script = nk_script if nk_script.exists() else None

	nodes = []

	if nk_script:

		nuke.nodePaste( nk_script )
		nodes.append( nuke.selectedNodes() )

	if nk_gizmo:

		n = nuke.createNode( nk_gizmo.basename() ) #gizmo.basename()
		nodes.append( n )

	( n.setSelected( True ) for n in nodes )	

	'la evaluacion no necesita contexto explicito, el contexto son los selected nodes'

	getattr( mod , 'invoke' , lambda : None )()

	log.info( ' cmd: << %s\n' % path.basename() )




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





















# def temporal_group_loader( script ):

# 	conn,xpos,ypos = nk.utils.click_info()

# 	group = nuke.createNode('Group' )

# 	group.run( lambda : nuke.scriptReadFile( script )  )

# 	group.setInput( 0 , conn  )

# 	group.setXYpos( xpos, ypos )
	
# 	gnodes = group.nodes()

# 	group.expand()

# 	return gnodes





# # nodes += __mod__.temporal_group_loader( script )

# conn,xpos,ypos = nk.utils.click_info()

# group = nuke.createNode('Group' )

# group.run( lambda : nuke.scriptReadFile( script )  )

# group.setInput( 0 , conn  )

# group.setXYpos( xpos, ypos )

# gnodes = group.nodes()

# group.expand()

# if len( gnodes ) == 1:



# nodes += gnodes



	# __mod__.LAST_INVOKE = path



# def repeat_last_invoke():

# 	path = __mod__.LAST_INVOKE

# 	if path:
# 		__mod__.invoke( path )

# 	else:
# 		print('INFO: No last invoked command')

	# selected = nuke.selectedNodes()
	# n = nuke.createNode( 'Dot' )
	# pos = n.xpos(),n.ypos()
	# nuke.undo()
	# [n.setSelected(True) for n in selected ]
	# return pos



# def command_levels( route ):

# 	chain = []

# 	while 1:

# 		chain.append( route )

# 		head,sep,tail = route.rpartition( '/' )

# 		if not sep: break

# 		route = head

# 	return list( reversed( chain ) )