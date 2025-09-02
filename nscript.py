



import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts
import inspect

import mdl

import nk

import copy
from contextlib import contextmanager


SEPS = 0


__mod__ = mdl.uber.uberModule()


##        #######     ###    ########  
##       ##     ##   ## ##   ##     ## 
##       ##     ##  ##   ##  ##     ## 
##       ##     ## ##     ## ##     ## 
##       ##     ## ######### ##     ## 
##       ##     ## ##     ## ##     ## 
########  #######  ##     ## ########  


def load_unode( path ,  delegated = 0 ): #ncls , ucls ,

	'Register user class and the path'

	path = mdl.shell( path , delegated = 1 + delegated)
	assert path.isfile()

	ucls = path.name()
	ncls = ucls.split('.')[0]

	# if ncls == 'Panel': ncls == 'PanelNode'

	stored = nk.USER_CLASSES.setdefault( ucls , path )

	if stored != path:

		log.warn( f'Duplicated ucls {ucls} ( NOT LOADED ) with path: {path}' )
		return

	nk.USER_CLASSES[ ucls ] = path

	log.info( f'  +unode : {path.basename()}' )	


	'pre-evaluation'
	path.module_eval()

	'apply unode callbacks'

	cbnames = nk.nscript.get_ucls_callbacks( ucls )

	for cbname in cbnames:

		if ncls != ucls:

			'Registramos el callback de la ncls (sin route)'
			nk.callback.apply_callback( cbname , ncls )

		'Registramos el callback de la ucls '
		route = path , cbname
		nk.callback.apply_callback( cbname , ucls , route )





 ######  ########  ########    ###    ######## ######## 
##    ## ##     ## ##         ## ##      ##    ##       
##       ##     ## ##        ##   ##     ##    ##       
##       ########  ######   ##     ##    ##    ######   
##       ##   ##   ##       #########    ##    ##       
##    ## ##    ##  ##       ##     ##    ##    ##       
 ######  ##     ## ######## ##     ##    ##    ######## 





@contextmanager
def active_user_class( ucls ):

	nk.ACTIVE_UCLS = ucls

	try:
		yield 
	
	finally:
		nk.ACTIVE_UCLS = None



def create_user_node( ucls , params = '' , inpanel = True , forceFloat = False ):

	with __mod__.active_user_class( ucls ):

		ncls = ucls.split('.')[0]

		if ncls == 'Panel':

			nuke.alert( f'Panels not supported ( {ucls} ), use PanelNode class instead' )
			return


		elif ncls == 'PanelNode':

			panel = nk.USER_PANELS.get( ucls , None )

			if panel:

				nk.nscript.rebuild_node( panel )

			else:

				panel = nuke.createNode( 'PanelNode' , params , inpanel = inpanel )
				
				nk.USER_PANELS[ ucls ] = panel


			panel.showControlPanel( forceFloat = forceFloat )

			# print( dir(panel) )

			return panel

		else:		

			node_name = ucls.replace( '.' , '_' ) #ucls.split('.')[-1]

			'inpanel define la forma de crear el nodo'

			params = f'name {node_name} ' +  params

			node = nuke.createNode( ncls , params , inpanel = inpanel )

			# node.setName( ucls )

			return node







 ######   ######## ########    ########     ###    ######## ##     ## 
##    ##  ##          ##       ##     ##   ## ##      ##    ##     ## 
##        ##          ##       ##     ##  ##   ##     ##    ##     ## 
##   #### ######      ##       ########  ##     ##    ##    ######### 
##    ##  ##          ##       ##        #########    ##    ##     ## 
##    ##  ##          ##       ##        ##     ##    ##    ##     ## 
 ######   ########    ##       ##        ##     ##    ##    ##     ## 



def get_ucls_path( ncls ):
	
	if not ncls: return None

	nscript_path = nk.USER_CLASSES.get( ncls , None )

	return nscript_path






 ######   ######## ########     ######  ########   ######  
##    ##  ##          ##       ##    ## ##     ## ##    ## 
##        ##          ##       ##       ##     ## ##       
##   #### ######      ##       ##       ########   ######  
##    ##  ##          ##       ##       ##     ##       ## 
##    ##  ##          ##       ##    ## ##     ## ##    ## 
 ######   ########    ##        ######  ########   ######  





'DEFINED CALLBACKS'

def get_ucls_callbacks( ucls ):

	'Get a set of callback names defined for the ucls'

	node_callbacks = []

	knob_names = []

	routes = []

	nscript_path = nk.nscript.get_ucls_path( ucls )
	
	if not nscript_path:
		return tuple()

	for TYPE,ROUTE,VALUE in nscript_path.traverse_module():

		name = ROUTE[-1]

		if TYPE == 'FunctionDef':

			'dupes'

			# full_route = ucls + '.' + '.'.join( ROUTE )

			# if full_route in routes:

			# 	log.warn( f'\n\n !! Duplicated callback definition {full_route}\n' )
			# 	continue

			# routes.append( full_route )


			''

			if name in knob_names:
				node_callbacks.append( 'knobChanged' )

			if hasattr( nuke , 'add' + name[0].upper() + name[1:] ):
				node_callbacks.append( name )


		elif TYPE == 'Name':

			'deps'

			knob_names.append( name )

			if isinstance( VALUE , nk.Dependency ):
				node_callbacks += nk.nscript.get_ucls_callbacks( VALUE.ucls  )

	ucbs = tuple( set( node_callbacks ) )	

	return ucbs






 ######   ######## ########    ########  ######## ########   ######  
##    ##  ##          ##       ##     ## ##       ##     ## ##    ## 
##        ##          ##       ##     ## ##       ##     ## ##       
##   #### ######      ##       ##     ## ######   ########   ######  
##    ##  ##          ##       ##     ## ##       ##              ## 
##    ##  ##          ##       ##     ## ##       ##        ##    ## 
 ######   ########    ##       ########  ######## ##         ######  

'DEPS'

def get_ucls_dependencies( ucls  ):

	deps = []

	nscript_path = nk.nscript.get_ucls_path( ucls )
	
	if not nscript_path:
		return []

	# deps.append( nscript_path )

	deps.append( ucls )

	for TYPE,ROUTE,VALUE in nscript_path.traverse_module():

		if TYPE == 'Name':

			if isinstance( VALUE , nk.Dependency ):
				
				deps += nk.nscript.get_ucls_dependencies( VALUE.ucls )				

	return deps				






 ######   ######## ########    ##    ## ##    ##  #######  ########   ######  
##    ##  ##          ##       ##   ##  ###   ## ##     ## ##     ## ##    ## 
##        ##          ##       ##  ##   ####  ## ##     ## ##     ## ##       
##   #### ######      ##       #####    ## ## ## ##     ## ########   ######  
##    ##  ##          ##       ##  ##   ##  #### ##     ## ##     ##       ## 
##    ##  ##          ##       ##   ##  ##   ### ##     ## ##     ## ##    ## 
 ######   ########    ##       ##    ## ##    ##  #######  ########   ######  

'KNOBS'

def get_ucls_knobs( ucls ):
	
	knobs = []

	nscript_path = nk.nscript.get_ucls_path( ucls )
	if not nscript_path:
		return [ nk.KnobError( f'Lost dependency <{ucls}>.node.py') ]


	END_TABS = [ None ]
	PREV = 0

	'Aqui el modulo debe ser evaluado forzosamente para regenerar los knobs'

	mod = nscript_path.module_eval()

	seps = 0

	for TYPE, ROUTE , VALUE in nscript_path.traverse_module():

		# print( 9999 , TYPE , ROUTE , VALUE )

		'El traverse es meramente estructural el codigo ya esta ejecutado'

		LEVEL = len(ROUTE)-1

		'<closures>'
		diff = PREV-LEVEL

		if diff > 0:
			for i in range( diff ):
				closure = END_TABS.pop()
				if closure:
					knobs.append( closure ) # node.addKnob( closure )

		PREV = LEVEL
		'</closures>'			

		name = ROUTE[-1]
		cur = VALUE

		if TYPE == 'Name':
			
			if isinstance( cur , nuke.Knob ):

				cur.setName( name )
				knobs.append( cur )

			elif isinstance( cur , nk.Dependency ):

				idx = 0 if cur.in_tab else 1
				
				knobs += nk.nscript.get_ucls_knobs( cur.ucls  )[ idx: ] #, knobs

		elif TYPE == 'ClassDef':

			if cur.__bases__ == ( nk.Tab, ):

				cur = nuke.Tab_Knob( name , name.replace('_',' ')  )
				knobs.append(cur)
				END_TABS.append( None )	
			
			elif cur.__bases__ == ( nk.TabGroup, ):	

				cur = nuke.BeginTabGroup_Knob( None )
				knobs.append(cur)
				cur = nuke.EndTabGroup_Knob( None )
				END_TABS.append( cur )	

			elif cur.__bases__ == ( nk.Group, ):	
		
				cur = nuke.Tab_Knob( name , name.replace('_',' ') , nuke.TABBEGINGROUP )
				knobs.append(cur)
				cur = nuke.Tab_Knob( '' , None , nuke.TABENDGROUP )
				END_TABS.append( cur)	

			elif cur.__bases__ == ( nk.ClosedGroup, ):	
		
				cur = nuke.Tab_Knob( name , name.replace('_',' ') , nuke.TABBEGINCLOSEDGROUP )
				knobs.append(cur)
				cur = nuke.Tab_Knob( '' , None , nuke.TABENDGROUP )
				END_TABS.append( cur)	


	return knobs	





#########################################  BUILD





########  ##     ## #### ##       ########   
##     ## ##     ##  ##  ##       ##     ##  
##     ## ##     ##  ##  ##       ##     ##  
########  ##     ##  ##  ##       ##     ##  
##     ## ##     ##  ##  ##       ##     ##  
##     ## ##     ##  ##  ##       ##     ##  
########   #######  #### ######## ########   


def build_node( node , ncls , ucls ,  rebuild = False ):

	
	# if ncls == 'Panel': ncls = 'PanelNode'

	'por aqui siempre entra un nodo, nunca la clase PanelNode'
	
	'Nodes inside locked live groups'
	if node.locked():
		log.warn( f'Node locked {node.fullName()}, unable to build')
		return

	if node.isClone():
		log.warn( f'Node clone {node.fullName()}, unable to build')
		return	

	'ucls not registered ( no unode file )'
	if ucls not in nk.USER_CLASSES:
		log.warn( f'Unregistered ucls {ucls}, unable to build')
		return


	deps = nk.nscript.get_ucls_dependencies( ucls )
	
	if not deps:
		return

	deps = [ nk.nscript.get_ucls_path( ucls ) for ucls in deps ]

	cur_mtimes = ' '.join(  [ str( p.mtime() ) for p in deps ]  )


	'code changed'

	sep	= node.knobs().get( nk.SEP_NAME , None )

	old_mtimes = sep.tooltip() if sep else None

	code_changed =  old_mtimes != cur_mtimes 		


	if rebuild or code_changed:

		
		log.info( f' >> Build Node: ( {ncls}/{ucls} ) {node.fullName()}' )

		'build node'
		if ncls == 'PanelNode':
			node.addKnob( nuke.BeginTabGroup_Knob() )

		'cleanup'
		values = __mod__.cleanup_node( node )


		'add sep knob'
		sep_value = '' if ucls == node.Class() else ucls	
		sep = nuke.String_Knob( nk.SEP_NAME , 'uclass' , sep_value )

		node.addKnob(  sep  )

		# rb = nuke.PyScript_Knob( 'build' , 'rebuild' , 'nk.nscript.rebuild_node()' )

		# node.addKnob(  rb  )

		# mdl.debug()
		
		if not mdl.DEVMODE:

			'Hide SEP knobs'

			user = node.knobs().get( 'User' , None )

			sep.setFlag( nuke.INVISIBLE )
			
			if user:
				user.setFlag( nuke.INVISIBLE )

		sep.setTooltip( cur_mtimes )

		'add knobs and restore values'

		KNOBS  = nk.nscript.get_ucls_knobs( ucls )

		for k in KNOBS:

			if k.name() in values:
				k.fromScript( values[ k.name() ])

			try:
				node.addKnob( k )
			except:
				raise RuntimeError( f'Error adding knob "{node.fullName()}.{k.name()}"' )


		log.info( f' << Build Node: ( {ncls}/{ucls} ) {node.fullName()}' )


	return True





########  ######## ########  ##     ## #### ##       ########  
##     ## ##       ##     ## ##     ##  ##  ##       ##     ## 
##     ## ##       ##     ## ##     ##  ##  ##       ##     ## 
########  ######   ########  ##     ##  ##  ##       ##     ## 
##   ##   ##       ##     ## ##     ##  ##  ##       ##     ## 
##    ##  ##       ##     ## ##     ##  ##  ##       ##     ## 
##     ## ######## ########   #######  #### ######## ########  




def rebuild_node( node = None ):

	node = node or nuke.thisNode()

	ncls = node.Class()

	ucls = ncls

	sep	= node.knobs().get( nk.SEP_NAME , None )

	if sep:

		'reset timestamp , get ucls'

		sep.setTooltip( '' )

		ucls = sep.value().strip() or ncls 


	ucls_path = nk.nscript.get_ucls_path( ucls )

	if ucls_path:

		'fuerza la reevaluacion del modulo'

		ucls_path.module_eval()

	nk.nscript.build_node( node , ncls , ucls  )






 ######  ##       ########    ###    ##    ## ##     ## ########  
##    ## ##       ##         ## ##   ###   ## ##     ## ##     ## 
##       ##       ##        ##   ##  ####  ## ##     ## ##     ## 
##       ##       ######   ##     ## ## ## ## ##     ## ########  
##       ##       ##       ######### ##  #### ##     ## ##        
##    ## ##       ##       ##     ## ##   ### ##     ## ##        
 ######  ######## ######## ##     ## ##    ##  #######  ##        



def cleanup_node( node ):

	values = {}

	names = [ k.name() for k in node.allKnobs() ]

	if nk.SEP_NAME in names:

		idx = names.index( nk.SEP_NAME )

		to_delete =  node.allKnobs()[idx:]

		for k in reversed( to_delete ):

			# if not k.getFlag(nuke.READ_ONLY):

			values[ k.name() ] = k.toScript()
			node.removeKnob( k )


	return values









########  ########   #######  ########  #######  
##     ## ##     ## ##     ##    ##    ##     ## 
##     ## ##     ## ##     ##    ##    ##     ## 
########  ########  ##     ##    ##    ##     ## 
##        ##   ##   ##     ##    ##    ##     ## 
##        ##    ##  ##     ##    ##    ##     ## 
##        ##     ##  #######     ##     #######  

'proto knobs'


class Tab:
	pass


nk.Tab = Tab


class Group:
	pass

nk.Group = Group


class ClosedGroup:
	pass

nk.ClosedGroup = ClosedGroup


class TabGroup:
	pass

nk.TabGroup = TabGroup






# class Section:
# 	pass


# nk.Section = Section



# def Section( label = '' , color = 'Cornsilk' ):

# 	if label: 
	
# 		label = f'<font size="4" color="{color}" face="Consolas">{label}</font>'

# 	return nuke.Text_Knob( '' , label , ' ' )



def Sep( value = ' ' ):

	knob = nuke.Text_Knob( f'sep{__mod__.SEPS}' , '' , value )
	__mod__.SEPS += 1

	return knob

nk.Sep = Sep




def Separator( value = ' ' ):
	
	parent_frame = inspect.currentframe().f_back

	sep_name = f'sep{__mod__.SEPS}'

	knob = nuke.Text_Knob( sep_name , '' , value )

	parent_frame.f_locals[ sep_name ] = knob

	__mod__.SEPS += 1

	return knob
	


nk.Separator = Separator



def KnobError( msg ):

	msg = label = f'<font size="4" color="red" face="Consolas">{msg}</font>'
	return nuke.Text_Knob( '' , None , msg )


nk.KnobError = KnobError


# def Button( label ):
# 	return nuke.PyScript_Knob( '' , label , 'nk.callbacks.generic_callback("updateUI")' , None )


class Dependency:
	def __init__( self , ucls , in_tab = True ):
		self.ucls = ucls
		self.in_tab = in_tab


nk.Dependency = Dependency


def get_proto_knob( att ):

	def proto_knob( label = None , value = None ,  flags = '' , tooltip = '' , _knob = getattr( nuke , att )  ):

		if _knob == nuke.Link_Knob:

			knob = _knob( '' , label )
			knob.setLink( value )


		elif _knob == nuke.PyScript_Knob:

			value = value or ''

			knob = _knob( '' , label , value )


		elif _knob == nuke.Pulldown_Knob:

			assert isinstance( value , dict )

			for k,v in value.items():

				value[k] = v or ''

			knob = _knob( '' , label , value )


		elif value == None:
			
			knob = _knob( '' , label )
		
		else:
			
			knob = _knob( '' , label , value )


		for flag in [ i for i in flags.split() if i ]:

			if flag.startswith('-'):
				knob.clearFlag( getattr( nuke , flag[1:] ) )
			else:
				knob.setFlag( getattr( nuke , flag ) )
		
		knob.setTooltip( tooltip )

		return knob

	return proto_knob


[ setattr( nk ,  att , get_proto_knob( att ) )  for att in  vars( nuke ).keys() if att.endswith( '_Knob' ) or att == 'PythonKnob' ]

