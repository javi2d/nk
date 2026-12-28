


import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import mdl
import nuke
import nk

from contextlib import contextmanager




IN_FOCUS = []


__mod__ = mdl.uberModule()






def active_node():


	print( nuke.root().shown() )


	if nuke.root().shown():

		return nuke.root()

	else:

		op = nuke.openPanels()

		print( op )

		if op:

			with nuke.thisGroup():

				return nuke.toNode( op[-1] )








# class Node:


# 	def __getattr__( self , att ):

# 		return nuke.thisNode()[ att ].value()

# 	def __setattr__( self , att , value ):

# 		knob = nuke.thisNode()[ att ]
# 		knob.setValue( value )





'Esto cuelga nuke si se hace con el root abierto'

# def active_nodes():

# 	return [ nuke.toNode( name) for name in nuke.openPanels() ]


# def active_node():

# 	return nuke.toNode( nuke.openPanels()[-1] )


 ######   ########   #######  ##     ## ########   ######  
##    ##  ##     ## ##     ## ##     ## ##     ## ##    ## 
##        ##     ## ##     ## ##     ## ##     ## ##       
##   #### ########  ##     ## ##     ## ########   ######  
##    ##  ##   ##   ##     ## ##     ## ##              ## 
##    ##  ##    ##  ##     ## ##     ## ##        ##    ## 
 ######   ##     ##  #######   #######  ##         ######  


@contextmanager
def parent( node = None ):

	node = nuke.thisNode()

	node.parent().begin()

	try:

		yield

	finally:

		node.parent().end()









 #######  ########   ######  
##     ## ##     ## ##    ## 
##     ## ##     ## ##       
##     ## ########   ######  
##     ## ##              ## 
##     ## ##        ##    ## 
 #######  ##         ######  


def set_focus(  kname ):

	node = nuke.thisNode()

	key = nk.script.script_path() , node.fullName()

	if key in __mod__.IN_FOCUS:
		return

	__mod__.IN_FOCUS.append( key )

	def thread():

		time.sleep( .1 )

		node[ kname ].clearFlag(0)

	mdl.mp.daemon( thread ).start()



def copy_location( src_node , trg_node , xoffset = 0 , yoffset = 0  ):

	trg_node.setXpos( src_node.xpos() + xoffset )
	trg_node.setYpos( src_node.ypos() + yoffset )



def reload( node ):

	if node.locked(): return

	reload_knob = node.knob( 'reload' )

	if reload_knob:
		reload_knob.execute()

	__mod__.update_autolabel( node )

	return node	



def update_autolabel( node ):
 	
	node = node or nuke.thisNode()

	label = node['label']


	# value = label.value().rstrip()
	# label.setValue( value )

	label.fromScript( label.toScript() )



########  ########    ###    ########  ######## ########   ######  
##     ## ##         ## ##   ##     ## ##       ##     ## ##    ## 
##     ## ##        ##   ##  ##     ## ##       ##     ## ##       
########  ######   ##     ## ##     ## ######   ########   ######  
##   ##   ##       ######### ##     ## ##       ##   ##         ## 
##    ##  ##       ##     ## ##     ## ##       ##    ##  ##    ## 
##     ## ######## ##     ## ########  ######## ##     ##  ######  



def same_path( path , filter , group = None ):

	'returns a list of readers with same path'

	readers = nuke.allNodes( filter , group ) if group else nuke.allNodes( filter , recurseGroups = True )

	readers = [ r for r in readers if nuke.filename(r) == path ]

	return readers


def read_from_write( wnode , frange = None , last_version = True , duplicate = True  ):

	path = nuke.filename( wnode )

	if not path:
		raise IOError( f'No such path in node {wnode.fullName()}' )

	path = mdl.shell( path )

	if last_version:
		path = path.last_version()


	with wnode.parent():

		readers = __mod__.same_path( path , 'Read' , wnode.parent() )
		
		if not duplicate and readers: 
			return None


		pattern = f'{path} {frange or wnode.frameRange()}'

		rnode = nuke.nodes.Read() #, inpanel = False 

		rnode['file'].fromUserText( pattern )

		rnode.setXpos( wnode.xpos() + 100 )
		rnode.setYpos( wnode.ypos()  )

		# rnode.autoplace()

		return rnode



def relink( node = None ):

	script_path = nk.script.script_path()

	default = script_path.parent() + '/' if script_path else '' 

	root = nuke.getFilename( 'Search Root' ,  pattern = '*/' , default = default )

	if not root: return

	root = mdl.shell( root )

	chains = []

	for P,D,F in root.walk():

		chains += [ P(d) for d in D ]


	readers = [ node ] if node else [ n for n in nuke.allNodes( recurseGroups = True ) if n.Class() in nk.READERS ]

	for n in readers:

		if not n.hasError(): continue

		knob = nuke.getReadFileKnob( n )

		path = nuke.filename( n )

		if not path: continue

		# print( path.tail() )

		# continue

		'TODO Ampliar el tail para reconocer mas chunks en caso que haya varios matches'

		path = mdl.shell( path )

		matches = [ p for p in chains if p.endswith( '/' + path.parent().name() ) ]

		if len( matches ) == 1: 

			knob.setValue( f'{matches[0]}/{path.basename()}'  )



##    ## ##    ##  #######  ########   ######  
##   ##  ###   ## ##     ## ##     ## ##    ## 
##  ##   ####  ## ##     ## ##     ## ##       
#####    ## ## ## ##     ## ########   ######  
##  ##   ##  #### ##     ## ##     ##       ## 
##   ##  ##   ### ##     ## ##     ## ##    ## 
##    ## ##    ##  #######  ########   ######  


''



def hide_system_knobs( node = None ):

	for k in node.allKnobs():

		if isinstance( k , nuke.Tab_Knob ):

			print( k.label() or '---' )



		# if isinstance( k , nuke.Tab_Knob ) and k.name() == 'User':
		# 	break

		# k.setFlag( nuke.INVISIBLE )	


def show_hidden_knobs( node ):

	for k in node.allKnobs():

		k.clearFlag( nuke.INVISIBLE )	














##     ##    ###    ##       ##     ## ########  ######  
##     ##   ## ##   ##       ##     ## ##       ##    ## 
##     ##  ##   ##  ##       ##     ## ##       ##       
##     ## ##     ## ##       ##     ## ######    ######  
 ##   ##  ######### ##       ##     ## ##             ## 
  ## ##   ##     ## ##       ##     ## ##       ##    ## 
   ###    ##     ## ########  #######  ########  ######  



def active_file_knob( node ):

	targets = ['proxy','file'] if nuke.root().proxy() else ['file','proxy']  

	active = None

	for kname in targets:

		if kname in node.knobs():

			knob = node[kname]

			if knob.value():

				active = knob 
				break

	return active	



def filename( node , replace = False ): # proxy_mode = None , 

		if replace:
			fn = nuke.filename( node ,  replace = nuke.REPLACE )
		else:
			fn = nuke.filename( node )

		if fn:
			return mdl.shell( fn )




def frames( node ):

	'Return list of single filenames of sequence'

	pattern = __mod__.filename( node )

	if pattern:

		# norm_path = pattern.normalize_padding()
		# frames = [ mdl.shell( norm_path % f ) for f in node.frameRange() ] if '%' in norm_path else [ pattern ]
		
		frames = pattern.seq_frames( node.frameRange() )

	else:

		frames = []

	return frames





def file_knobs( node ):

	for knob in [ k for k in node.allKnobs() if k.Class() == 'File_Knob' and k.name() in 'file proxy'.split() ]:

		value = knob.getText().strip()

		value = mdl.shell( value ) if value else ''

		yield knob , value






def write_knobs( node ):

	return node.writeKnobs( nuke.WRITE_ALL | nuke.TO_SCRIPT | nuke.TO_VALUE | nuke.WRITE_USER_KNOB_DEFS | nuke.WRITE_NON_DEFAULT_ONLY )









##     ## ######## ########   ######  ####  #######  ##    ## 
##     ## ##       ##     ## ##    ##  ##  ##     ## ###   ## 
##     ## ##       ##     ## ##        ##  ##     ## ####  ## 
##     ## ######   ########   ######   ##  ##     ## ## ## ## 
 ##   ##  ##       ##   ##         ##  ##  ##     ## ##  #### 
  ## ##   ##       ##    ##  ##    ##  ##  ##     ## ##   ### 
   ###    ######## ##     ##  ######  ####  #######  ##    ## 





# def set_node_version( node , version ):

# 	knobs = [ ( k , k.value() ) for k in node.allKnobs() if k.name() in ('file','proxy') and k.value() ]

# 	for knob,value in knobs:

# 		new_value = mdl.shell( value ).set_version( version )

# 		node.readKnobs( '%s {%s}' % ( knob.name() , new_value  ) )


def increment_node_version( node ):

	active = __mod__.active_file_knob( node )

	if not active: return

	fn = mdl.shell( active.value() )

	node.readKnobs( '%s {%s}' % ( active.name() , fn.increment_version()  ) )	

	return node



def next_node_version( node ):

	active = __mod__.active_file_knob( node )

	if not active: return

	fn = mdl.shell( active.value() )

	node.readKnobs( '%s {%s}' % ( active.name() , fn.next_version()  ) )	

	return node



def decrement_node_version( node ):

	active = __mod__.active_file_knob( node )

	if not active: return

	fn = mdl.shell( active.value() )

	node.readKnobs( '%s {%s}' % ( active.name() , fn.decrement_version()  ) )	

	return node



def prev_node_version( node ):

	active = __mod__.active_file_knob( node )

	if not active: return

	fn = mdl.shell( active.value() )

	node.readKnobs( '%s {%s}' % ( active.name() , fn.prev_version()  ) )	

	return node







########  ######## ########   ######  
##     ## ##       ##     ## ##    ## 
##     ## ##       ##     ## ##       
##     ## ######   ########   ######  
##     ## ##       ##              ## 
##     ## ##       ##        ##    ## 
########  ######## ##         ######  



'deps'


def deps( node ):

	nodes = [ node ]

	result = []

	while nodes:

		node = nodes.pop()
		result.append( node )
		deps = node.dependencies() # nuke.INPUTS | nuke.HIDDEN_INPUTS | nuke.EXPRESSIONS
		new = [ n for n in deps if n not in result + nodes ]
		nodes.extend( new )

	return result



def viewer_deps():

	viewer = nuke.activeViewer()

	if not viewer:
		return []

	return __mod__.deps( viewer.node() )





##     ##    ###     ######  ##     ## 
##     ##   ## ##   ##    ## ##     ## 
##     ##  ##   ##  ##       ##     ## 
######### ##     ##  ######  ######### 
##     ## #########       ## ##     ## 
##     ## ##     ## ##    ## ##     ## 
##     ## ##     ##  ######  ##     ## 



def deps_hash( node ):

	# deps = __mod__.deps( node )[1:]

	deps = []

	for dep in __mod__.deps( node )[1:]:

		deps.append( dep )

		if dep.Class() == 'Group':

			# deps += __mod__.deps( dep.output() )[1:]
			
			'Esto es mucho mas rapido'

			deps += dep.nodes()


	serialize =  lambda node: node.writeKnobs(  nuke.TO_SCRIPT  | nuke.WRITE_USER_KNOB_DEFS | nuke.WRITE_NON_DEFAULT_ONLY )

	deps = tuple( f'{n.fullName()} {serialize(n)}' for n in deps )

	return str( hash(deps) )


