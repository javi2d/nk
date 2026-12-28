


import nuke
import fnmatch

import nk
import mdl


'Podemos crear el comando desde el propio fichero'


__mod__ = mdl.uberModule()

def invoke( route = f'Nuke/Panels/{__name__}' , shortcut = '' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )




def onBuild():

	# with nk.TabGroup():

	# with nk.Tab( 'Search & Replace' ):
	
	nk.Label('Search & Replace')

	nk.String_Knob('sr_find' , 'from' , '' )
	nk.File_Knob( 'sr_repl' , 'to'  )
	
	nk.Sep()

	nk.PyScript_Knob( 'sr_op_find' , 'find', flags = 'STARTLINE' )
	nk.PyScript_Knob( 'sr_op_switch' , 'switch'  )
	nk.PyScript_Knob( 'sr_op_replace' , 'replace' )

	# with nk.Tab( 'Search & Replace2' ):
	
	# 	nk.Label('Search & Replace')



def onCreate():

	print( '-> onCreate' , type( nuke.thisNode() )  )


def knobChanged(): pass


def showPanel():

	print( '-> showPanel' , nuke.thisNode().Class()  )



# def onUserCreate():

# 	print( 'UserCreated' , nuke.thisNode() )
# 	pass


# def sr_switch():



# 	sr_find_value = nuke.knob( 'sr_find' ).strip()
# 	sr_repl_value = nuke.knob( 'sr_repl' ).strip()

# 	# mdl.debug()

# 	nuke.knob( 'sr_find' , sr_repl_value )
# 	nuke.knob( 'sr_repl' , sr_find_value )


# def sr_find():

# 	print( 888 , nuke.thisKnob().value() )


# def showPanel():

# 	n = nuke.thisNode()

# 	print( dir(n) )



# 	# k = nuke.thisNode()['sr_find']

# 	# k.setFlag(0)
# 	# k.warning( 'hello' )

# 	# # nk.node.set_focus( 'sr_find' )

# 	# print( 888 )

# def onCreate():

# 	with fbp.USER_DATA.data() as data:

# 		last = data.setdefault( 'SEARCH_REPLACE' , ( '' , '' ) )

# 	nuke.knob( 'sr_find' , last[0] )
# 	nuke.knob( 'sr_repl' , last[1] )


# def sr_replace():

# 	nodes = nuke.selectedNodes() or nuke.allNodes( recurseGroups = True )
	
# 	values = sr_find_value , sr_repl_value = nuke.knob( 'sr_find' ) , nuke.knob('sr_repl')

# 	assert all( values )

# 	# with SR_DATA.data() as data:
# 	# 	data.setdefault( 'search_replace' , {} )[ nk.script.script_path() ] = values

# 	counter = 0

# 	for node in nodes:

# 		file_knob = nuke.getReadFileKnob( node )
# 		if not file_knob: continue

# 		for kname in ('file','proxy'):

# 			file_knob = node.knob( kname )

# 			if file_knob:

# 				old_value = file_knob.value()

# 				new_value = old_value.replace( sr_find_value , sr_repl_value , 1 )

# 				if new_value != old_value:

# 					file_knob.setValue( new_value  )
# 					counter += 1
	


# 	nuke.message( 'Filename replaced in %s places' % counter )





