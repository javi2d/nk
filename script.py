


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

__mod__ = mdl.uber.uberModule()





 ######   ######  ########  #### ########  ######## 
##    ## ##    ## ##     ##  ##  ##     ##    ##    
##       ##       ##     ##  ##  ##     ##    ##    
 ######  ##       ########   ##  ########     ##    
	  ## ##       ##   ##    ##  ##           ##    
##    ## ##    ## ##    ##   ##  ##           ##    
 ######   ######  ##     ## #### ##           ##   



def script_path():
	
	name = nuke.tcl( 'value root.name' )
	return mdl.shell( name.strip() ) if name else None


def script_changed():
	
	return nuke.root().modified()



def script_close():

	root_name = nuke.root()['name'].value()
	root_modified  = nuke.root().modified()

	if not root_name and not root_modified:

		script = __mod__.LAST_SCRIPT_CLOSED or nuke.recentFile(1)
		nuke.scriptOpen( script )

	else:

		if root_name:
			__mod__.LAST_SCRIPT_CLOSED = root_name

		with nk.utils.undo_disabled():
			nuke.scriptClose()



def script_clear():

	with nk.utils.undo_disabled():
		nuke.scriptClear()





def read_script_name( script_path ):

	fsh = mdl.shell( script_path , delegated = 1 )

	active = False

	lines = 0

	try:

		for line in fsh.readlines():

			if line.strip().startswith('Root {'):
				
				active = True

			if active:

				if lines > 3:

					return None

				elif line.strip().startswith('name '):

					name_value = line.strip().replace( 'name ', '' ).strip()

					if not name_value:
					
						return None

					src = mdl.shell( name_value )
		
					return src

				else:

					lines += 1

					continue

	except:

		return

		# log.warn( f'Unable to read file : {fsh}')



			






#### ##     ## ########   #######  ########  ######## 
 ##  ###   ### ##     ## ##     ## ##     ##    ##    
 ##  #### #### ##     ## ##     ## ##     ##    ##    
 ##  ## ### ## ########  ##     ## ########     ##    
 ##  ##     ## ##        ##     ## ##   ##      ##    
 ##  ##     ## ##        ##     ## ##    ##     ##    
#### ##     ## ##         #######  ##     ##    ##    




def import_nodes( path ):

	path = mdl.shell( path , delegated = 1 )

	group = nuke.createNode( 'Group' )

	group.setName( 'IMPORT_SCRIPT' )
	group['label'].setValue( path.basename() )
	group['tile_color'].setValue( 0x880093ff )

	with group:

		nuke.nodePaste( path )

		'TODO mover todos los nodos la diff entre el output y el centro'


		nuke.zoomToFitSelected()
		nuke.nodeCopy('%clipboard%')

	return group





######## ##     ## ########   #######  ########  ######## 
##        ##   ##  ##     ## ##     ## ##     ##    ##    
##         ## ##   ##     ## ##     ## ##     ##    ##    
######      ###    ########  ##     ## ########     ##    
##         ## ##   ##        ##     ## ##   ##      ##    
##        ##   ##  ##        ##     ## ##    ##     ##    
######## ##     ## ##         #######  ##     ##    ##    



def get_script_header():

	'get the current script header up to the root node'

	script_path = nk.script.script_path()

	active = False

	header = ''

	for line in script_path.readlines():

		header += line

		if line == 'Root {\n':
			active = True

		if line == '}\n' and active:
			break

	return header		




def export_selected_nodes( path ):

	'Export selected nodes + root to path'

	path = mdl.shell( path , delegated = 1 )

	script = __mod__.get_script_header()

	if nuke.selectedNodes():

		nuke.nodeCopy('%clipboard%')
		script += nk.pyside.QtGui.QGuiApplication.clipboard().text()

	assert script , 'Nothing to save'

	with path.w() as f:

		f.write( script )

		return True




def export_dependent_nodes( node , trg ):

	'export dependent nodes of <node> to trg file'

	deps = nk.node.deps( node )

	output_nodes = [ n for n in deps if n.Class() == 'Output' ]

	assert not output_nodes, 'No output node allowed in export'

	out = nuke.nodes.Output( 
		name = 'Output',
		tile_color = 0x721f96ff, #green
		note_font_color = '4294967295', #white
		label = str( time.asctime() )

		)

	out.setInput( 0 , node )

	nk.node.copy_location( node , out , 0 , 120 )	

	deps.append( out )

	[ n.setSelected(True) for n in deps ]	

	__mod__.export_selected_nodes( trg )

	nuke.delete( out )

	node.selectOnly()









 #######  ##      ## ##    ## ######## ########   ######  ##     ## #### ########  
##     ## ##  ##  ## ###   ## ##       ##     ## ##    ## ##     ##  ##  ##     ## 
##     ## ##  ##  ## ####  ## ##       ##     ## ##       ##     ##  ##  ##     ## 
##     ## ##  ##  ## ## ## ## ######   ########   ######  #########  ##  ########  
##     ## ##  ##  ## ##  #### ##       ##   ##         ## ##     ##  ##  ##        
##     ## ##  ##  ## ##   ### ##       ##    ##  ##    ## ##     ##  ##  ##        
 #######   ###  ###  ##    ## ######## ##     ##  ######  ##     ## #### ##        



def script_release_ownership():

	script_path = nk.script.script_path()	
	
	if script_path:

		script_path.release_ownership()

	# nuke.toNode('preferences')['DAGBackColor'].setValue( 825307647 )

	# return __mod__.script_owned()



def script_owned():

	script_path = nk.script.script_path()

	dag_color = 825307647 # owned

	if script_path:
		
		owned = script_path.owned( claim = True )

		if not owned: 
			dag_color = 1041437183

	else:
		'no script path'
		owned = True

	nuke.toNode('preferences')['DAGBackColor'].setValue( dag_color )	

	return owned


def script_claim_ownership():

	script_path = nk.script.script_path()
	
	if not __mod__.script_owned():

		if nuke.ask( f'File locked by {script_path.owner()} , unlock?' ):
			script_path.grab_ownership()
	
	return __mod__.script_owned()




