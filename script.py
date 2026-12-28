
'Extension functions'

import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts

import mdl
import nk

from contextlib import contextmanager


LAST_SCRIPT_CLOSED = None

BRACKETS_FIXED = False


__mod__ = mdl.uberModule()







 ######   ######  ########  #### ########  ######## 
##    ## ##    ## ##     ##  ##  ##     ##    ##    
##       ##       ##     ##  ##  ##     ##    ##    
 ######  ##       ########   ##  ########     ##    
	  ## ##       ##   ##    ##  ##           ##    
##    ## ##    ## ##    ##   ##  ##           ##    
 ######   ######  ##     ## #### ##           ##   



def script_path():
	
	path = nuke.tcl( 'value root.name' )  #or '$NUKE_TEMP_DIR/.autosave'

	return mdl.shell( path ) if path else None


# def script_name():

# 	path = __mod__.script_path()
# 	return path.basename() if path else 'untitled'



# def script_changed():
	
# 	return nuke.root().modified()


def script_close():

	root_name = nuke.root()['name'].value()
	root_modified  = nuke.root().modified()

	if not root_name and not root_modified:

		script = __mod__.LAST_SCRIPT_CLOSED or nuke.recentFile(1)

		if script:
			nuke.scriptOpen( script )

	else:

		if root_name:
			__mod__.LAST_SCRIPT_CLOSED = root_name

		with __mod__.undo_disabled():
			nuke.scriptClose()

		

def script_clear():

	with __mod__.undo_disabled():
		nuke.scriptClear()





#### ##     ## ########   #######  ########  ######## 
 ##  ###   ### ##     ## ##     ## ##     ##    ##    
 ##  #### #### ##     ## ##     ## ##     ##    ##    
 ##  ## ### ## ########  ##     ## ########     ##    
 ##  ##     ## ##        ##     ## ##   ##      ##    
 ##  ##     ## ##        ##     ## ##    ##     ##    
#### ##     ## ##         #######  ##     ##    ##    




def import_nodes( path ):

	path = mdl.shell( path , delegated = 1 )

	with nuke.lastHitGroup():

		group = nuke.createNode( 'Group' )

		group.setName( 'IMPORT_SCRIPT' )
		group['label'].setValue( path.basename() )
		group['tile_color'].setValue( 0x880093ff )

	with group:

		nuke.scriptSource( path )

		nuke.zoomToFitSelected()
		nuke.nodeCopy('%clipboard%')

	return group




 ######  ######## ##       ########  ######  ######## 
##    ## ##       ##       ##       ##    ##    ##    
##       ##       ##       ##       ##          ##    
 ######  ######   ##       ######   ##          ##    
	  ## ##       ##       ##       ##          ##    
##    ## ##       ##       ##       ##    ##    ##    
 ######  ######## ######## ########  ######     ##    


def select_only( nodes ):

	__mod__.clear_selection()

	[ n.setSelected( True ) for n in nodes ]	



def set_selected( nodes  ):

	[ n.setSelected( True ) for n in nodes ]


# @mdl.clock.performance
def clear_selection():

	'recursive no funciona, lo hace solo en el currentGroup'

	for n in nuke.selectedNodes(): #recursive = recursive
		n.setSelected(False)



def select_dependent( *nodes ):
	
	'Add dependent nodes to selection'

	nodes = nodes or nuke.selectedNodes()

	__mod__.clear_selection()

	for n in nodes:

		deps = nk.node.deps( n )

		__mod__.set_selected( deps )

	return nuke.selectedNodes()



def select_connected():

	'Select connected nodes '

	nuke.selectConnectedNodes()


'By attribute'

def select_same_color():
	return nuke.selectSimilar( nuke.MATCH_COLOR )


def select_same_class():
	return  nuke.selectSimilar( nuke.MATCH_CLASS )


def select_same_label():
	return nuke.selectSimilar( nuke.MATCH_LABEL )






######## ##     ## ########   #######  ########  ######## 
##        ##   ##  ##     ## ##     ## ##     ##    ##    
##         ## ##   ##     ## ##     ## ##     ##    ##    
######      ###    ########  ##     ## ########     ##    
##         ## ##   ##        ##     ## ##   ##      ##    
##        ##   ##  ##        ##     ## ##    ##     ##    
######## ##     ## ##         #######  ##     ##    ##    





def export_dependencies(  trg  , *nodes  ):

	cur_sel = nuke.selectedNodes()

	'Permitir solo a nivel de root'

	try:

		__mod__.select_dependent( *nodes )

		__mod__.export_selected( trg  )

	finally:

		__mod__.select_only( cur_sel )



def export_selected( trg , include_root = True ):

	'Export selected nodes + root to trg'

	trg = mdl.shell( trg , delegated = 1 )

	# for n in nuke.selectedNodes(recursive=True):
	# 	if n.parent() != nuke.root():
	# 		n.setSelected(False)

	script = __mod__.selection_to_script()

	if include_root:

		script = __mod__.root_to_script() + script

	trg.parent().mkdir()

	trg.write( script )

	log.debug( f'Export Selected Nodes:\n\t{trg}\n' )

	return True




def root_to_script():

	root_flags = ( nuke.TO_SCRIPT | nuke.WRITE_USER_KNOB_DEFS | 
				nuke.WRITE_NON_DEFAULT_ONLY | nuke.WRITE_ALL )

	return "Root {\n" + nuke.root().writeKnobs( root_flags ) + "\n}\n"


def selection_to_script():

	nuke.nodeCopy('%clipboard%')
	clipboard = nk.pyside.QtGui.QGuiApplication.clipboard().text()

	return clipboard



def group_to_script():

	script = __mod__.selection_to_script()

	active = False
	ingroup = False

	lines = []

	for line in script.splitlines():

		if line == 'Group {':

			active = True
			ingroup = True

		if line == '}':

			ingroup = False

		if ingroup:

			lstrip = line.strip()
			targets = 'name','selected','xpos','ypos'
			if lstrip.startswith( targets ):
				continue

		if active:
			lines.append( line )

	script = '\n'.join( lines )
	return script



def gizmo_to_script():

	script = __mod__.group_to_script().replace('Group {' , 'Gizmo {' , 1 )

	return script






def deps_hash(  node ):

	'Permitir solo a nivel de root'

	# with nuke.lastHitGroup():

	cur_sel = nuke.selectedNodes()

	try:

		__mod__.select_dependent( node )

		node.setSelected( False )

		deps = nuke.selectedNodes()

		if deps:

			script = __mod__.selection_to_script()

			return str( hash( script ) )

	finally:

		__mod__.select_only( cur_sel )









##     ## ##    ## ########   #######  
##     ## ###   ## ##     ## ##     ## 
##     ## ####  ## ##     ## ##     ## 
##     ## ## ## ## ##     ## ##     ## 
##     ## ##  #### ##     ## ##     ## 
##     ## ##   ### ##     ## ##     ## 
 #######  ##    ## ########   #######  







# @contextmanager
# def undo_group():

# 	undo = nuke.Undo()

# 	undo.begin()
# 	try:
# 		yield undo
# 	except:
# 		undo.cancel()
# 		raise
# 	finally:
# 		undo.end()


@contextmanager
def undo_block():

	undo = nuke.Undo()

	undo.begin()
	try:
		yield
	finally:
		undo.cancel()   # siempre deshace, tanto si hay error como si no


@contextmanager
def undo_disabled():

	undo = nuke.Undo()

	undo.begin()
	undo.disable()
	try:
		yield undo
	except:
		undo.cancel()
		raise
	finally:
		undo.enable()
		undo.end()





##     ## ######## #### ##        ###### 
##     ##    ##     ##  ##       ##    ##
##     ##    ##     ##  ##       ##      
##     ##    ##     ##  ##        ###### 
##     ##    ##     ##  ##             ##
##     ##    ##     ##  ##       ##    ##
 #######     ##    #### ########  ###### 


def fix_brackets():
	
	'esto se usa en root.onCreate()'

	if nuke.GUI and not __mod__.BRACKETS_FIXED:

		from hiero.ui import findMenuAction
		cmds = 'Previous Pane','Next Pane','Previous Tab','Next Tab'
		[ findMenuAction( cmd ).setShortcut( nk.pyside.QtGui.QKeySequence() ) for cmd in cmds ]

		__mod__.BRACKETS_FIXED = True	





# @nk.cmd( 'Nuke/nk_script_tester' , shortcut = 'F1' )
# def tester():

# 	pos = None

# 	with __mod__.undo_block():

# 		n = nuke.createNode( 'Dot' )
# 		pos = n.xpos(), n.ypos()

# 	print( pos )


'esta funcion se puede hacer para tener la info basica para reeemplazar nodos'

def click_info():

	selected = nuke.selectedNodes()
	n = nuke.createNode( 'Dot' )
	xpos = n.xpos()
	ypos = n.ypos()
	conn = n.input(0)
	nuke.undo()
	[n.setSelected(True) for n in selected ]
	return conn , xpos , ypos



'group'
def selection_centroid():

	nodes = nuke.selectedNodes()

	assert nodes, 'No selected nodes'

	xpos = sum( [ n.xpos() for n in nodes ] )/len(nodes)
	ypos = sum( [ n.ypos() for n in nodes ] )/len(nodes)

	return xpos,ypos






# @nk.cmd( 'Nuke/nk_script_tester' , shortcut = 'F1' )
# def tester():

# 	trg = mdl.shell( 'hello.jpg' )

# 	__mod__.capture_viewer( trg )



def capture_viewer( trg ):
	
	'capture viewer frame'
	viewer = nuke.activeViewer().node()
	viewer.capture( trg + '.jpg' )



def rgb2hex( r = 0 , g = 0 , b = 0 ):

	return int('%02x%02x%02x%02x' % (r*255,g*255,b*255,1),16)




