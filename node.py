

import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts

import mdl
import nk

from contextlib import contextmanager



__mod__ = mdl.uber.uberModule()




##     ## ######## #### ##        ######  
##     ##    ##     ##  ##       ##    ## 
##     ##    ##     ##  ##       ##       
##     ##    ##     ##  ##        ######  
##     ##    ##     ##  ##             ## 
##     ##    ##     ##  ##       ##    ## 
 #######     ##    #### ########  ######  




def write_knobs( node = None ):

	node = node or nuke.thisNode()

	return node.writeKnobs( nuke.WRITE_ALL | nuke.TO_VALUE | nuke.WRITE_USER_KNOB_DEFS | nuke.WRITE_NON_DEFAULT_ONLY )



def reload( node ):

	reload_knob = node.knob( 'reload' )

	if reload_knob: reload_knob.execute()

	return node


IN_FOCUS = []


def set_focus( kname  , always = False ):

	node = nuke.thisNode()

	knob = node[ kname ]

	if not knob: return

	def focus( knob = knob ):
		
		nuke.executeInMainThread( lambda: knob.setFlag(0) )

	mdl.mp.thread( focus ).start()

	return



	# #key = nuke.fromNode( node ) , kname

	# key = hash( node )

	# if key not in IN_FOCUS:

	# 	def focus( knob = knob ):
			
	# 		nuke.executeInMainThread( lambda: knob.setFlag(0) )

	# 	IN_FOCUS.append( key )

	# 	mdl.mp.thread( focus ).start()



def copy_location( source , target , xoffset = 0 , yoffset = 0  ):

	target.setXpos( source.xpos() + xoffset )
	target.setYpos( source.ypos() + yoffset )





########  ########    ###    ########  ######## ########  
##     ## ##         ## ##   ##     ## ##       ##     ## 
##     ## ##        ##   ##  ##     ## ##       ##     ## 
########  ######   ##     ## ##     ## ######   ########  
##   ##   ##       ######### ##     ## ##       ##   ##   
##    ##  ##       ##     ## ##     ## ##       ##    ##  
##     ## ######## ##     ## ########  ######## ##     ## 




def is_reader( node ):

	return node.Class() in nk.READERS


def all_readers( recursive = False ):

	return [ n for n in nuke.allNodes( recurseGroups = recursive ) if __mod__.is_reader(n) ]


def file_knobs( node ):

	for knob in [ k for k in node.allKnobs() if k.Class() == 'File_Knob']:

		value = knob.getText().strip()

		value = mdl.shell( value ) if value else ''

		yield knob , value













########     ###    ######## ##     ## 
##     ##   ## ##      ##    ##     ## 
##     ##  ##   ##     ##    ##     ## 
########  ##     ##    ##    ######### 
##        #########    ##    ##     ## 
##        ##     ##    ##    ##     ## 
##        ##     ##    ##    ##     ## 



def swap_paths( node ):

	frange = str( node.frameRange() )

	f = node['file'].value().strip()
	p = node['proxy'].value().strip()

	node['file'].fromUserText( f'{p} {frange}')
	node['proxy'].fromUserText( f'{f} {frange}' )



def next_node_version( node ):

	fn = nk.node.filename( node )
	
	next_version = fn.next_version().get_version()

	__mod__.set_node_version( node , next_version )

	return node



def prev_node_version( node ):


	fn = nk.node.filename( node )
	
	prev_version = fn.prev_version().get_version()

	__mod__.set_node_version( node , prev_version )

	return node



def set_node_version( node , version ):

	knobs = [ ( k , k.value() ) for k in node.allKnobs() if k.name() in ('file','proxy') and k.value() ]

	for knob,value in knobs:

		new_value = mdl.shell( value ).set_version( version )

		node.readKnobs( '%s {%s}' % ( knob.name() , new_value  ) )





def filename( node ,  proxy_mode = None , replace = False ):
		
	'return active filename of node'

	root = nuke.root()
	
	proxy_mode = root.proxy() if proxy_mode == None else proxy_mode

	with nk.render.proxy_mode( proxy_mode ):

		if replace:
			
			fn = nuke.filename( node ,  replace = nuke.REPLACE )
		
		else:
			fn = nuke.filename( node )

		if fn:
			return mdl.shell( fn )
		else: 
			None


def frames( node ):

	'Return list of single filenames of sequence'

	pattern = nk.node.filename( node )

	if pattern:

		# norm_path = pattern.normalize_padding()

		# frames = [ mdl.shell( norm_path % f ) for f in node.frameRange() ] if '%' in norm_path else [ pattern ]

		frames = pattern.seq_frames( node.frameRange() )


	else:

		frames = []

	return frames






 ######   #######  ##    ## ##    ## 
##    ## ##     ## ###   ## ###   ## 
##       ##     ## ####  ## ####  ## 
##       ##     ## ## ## ## ## ## ## 
##       ##     ## ##  #### ##  #### 
##    ## ##     ## ##   ### ##   ### 
 ######   #######  ##    ## ##    ## 




def deps( node ):

	nodes = [ node ]

	result = []

	while nodes:

		node = nodes.pop()
		result.append( node )
		deps = node.dependencies( nuke.INPUTS | nuke.HIDDEN_INPUTS | nuke.EXPRESSIONS ) #
		new = [ n for n in deps if n not in result + nodes ]
		nodes.extend( new )

	return result



def viewer_deps():

	viewer = nuke.activeViewer()

	if not viewer:

		return []

	nodes = [ viewer.node() ]

	result = []

	while nodes:

		node = nodes.pop()
		result.append( node )
		deps = node.dependencies( nuke.INPUTS | nuke.HIDDEN_INPUTS ) #
		new = [ n for n in deps if n not in result + nodes ]
		nodes.extend( new )

	return result



def select_dependent( nodes = None ):
	
	'Add dependent nodes to selection'

	nodes = nodes or nuke.selectedNodes()

	result = []

	for n in nodes:

		deps = nk.node.deps( n )
		
		__mod__.set_selected( deps )


	return nuke.selectedNodes()	




def select_connected():

	'Select connected nodes '

	nuke.selectConnectedNodes()




def get_connected():

	with __mod__.unselection():
		
		__mod__.select_connected()
		
		nodes = nuke.selectedNodes()

	return nodes
	







 ######     ###    ##     ## ######## 
##    ##   ## ##   ###   ### ##       
##        ##   ##  #### #### ##       
 ######  ##     ## ## ### ## ######   
      ## ######### ##     ## ##       
##    ## ##     ## ##     ## ##       
 ######  ##     ## ##     ## ######## 



'By attribute'

def select_same_color():
	return nuke.selectSimilar( nuke.MATCH_COLOR )


def get_same_color():

	with __mod__.unselection():
		
		__mod__.select_same_color()
		
		nodes = nuke.selectedNodes()

	return nodes


def select_same_class():
	return  nuke.selectSimilar( nuke.MATCH_CLASS )

def select_same_label():
	return nuke.selectSimilar( nuke.MATCH_LABEL )





 ######  ######## ##       ########  ######  ######## ####  #######  ##    ## 
##    ## ##       ##       ##       ##    ##    ##     ##  ##     ## ###   ## 
##       ##       ##       ##       ##          ##     ##  ##     ## ####  ## 
 ######  ######   ##       ######   ##          ##     ##  ##     ## ## ## ## 
	 ## ##       ##       ##       ##          ##     ##  ##     ## ##  #### 
##    ## ##       ##       ##       ##    ##    ##     ##  ##     ## ##   ### 
 ######  ######## ######## ########  ######     ##    ####  #######  ##    ## 


@contextmanager
def unselection():

	'Hacemos una operacion sin eliminar la seleccion actual'

	cur_sel = nuke.selectedNodes()
	
	__mod__.clear_selection()
	try:
		yield
	except:
		raise
	finally:
		__mod__.clear_selection()
		__mod__.set_selected( cur_sel )


def clear_selection():

	nuke.selectAll()
	nuke.invertSelection()



def set_selected( nodes ):

	[ n.setSelected( True ) for n in nodes ]



def select_in_error( recursive = False ):

	nodes = __mod__.get_in_error( recursive = recursive )

	__mod__.clear_selection()
	__mod__.set_selected( nodes )
	

def get_in_error( recursive = False ):

	nodes = [ n for n in nuke.allNodes( recurseGroups = recursive ) if n.hasError() ]

	return nodes

'??? revisar la utilidad de esta funcion'
def readers_in_error( recursive = True ):

	cond = lambda n: n.hasError() and nuke.filename( n ) 
	error = [ n for n in nuke.allNodes( recurseGroups = recursive ) if cond(n) ]
	return error








