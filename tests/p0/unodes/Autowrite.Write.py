

import logging
log = logging.getLogger(__name__)

import os

import nuke
import mdl
import nk


from contextlib import contextmanager


__mod__ = mdl.uberModule()



def invoke( route = f'Nodes/Image/{__name__}' , shortcut = 'w' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )





def onBuild():


	with nk.Tab( 'autowrite' ):

		nk.Boolean_Knob( 'overwrite' , 'overwrite' )

		nk.Boolean_Knob( 'prerender' , 'prerender' )

		nk.PyScript_Knob( 'refresh'  )

		nk.Sep()

		nk.PyScript_Knob( 'quick_render' , 'quick render' , flags = 'STARTLINE' )



def updateUI():


	print( 'UpdateUI')	

	return


	__mod__.Extra.refresh_node()


def reading():

	node = nuke.thisNode()
	
	node['postage_stamp'].setValue( node['reading'].value() )


def onCreate():

	node = nuke.thisNode()

	print( f'Created {node.fullName()}' )

	# for k in node.allKnobs():

	# 	print( k.Class() , k.name() )


	# tabs = [ k for k in node.allKnobs() if isinstance( k , nuke.Tab_Knob ) ]

	# for t in tabs[:-1]:

	# 	print( t , t.label() )

	# 	t.setFlag( nuke.INVISIBLE )


	node['checkHashOnRead'].setValue( False )

	__mod__.Extra.refresh_node()


def quick_render():

	node = nuke.thisNode()

	frange = node.frameRange()

	def thread( node = node , frange = frange ):

		proc = lambda: nuke.execute( node , frange.first() , frange.last()  , continueOnError = True )

		nuke.executeInMainThread( proc )

	mdl.mp.daemon( thread ).start()



def knobChanged():

	kname = nuke.thisKnob().name()

	if kname in 'xpos ypos file file_type':
		return

	print( '?' , kname )

	__mod__.Extra.refresh_node()


def addBeforeBackgroundRender( id ):

	__mod__.beforeRender()




def beforeRender():

	return

	__mod__.Extra.refresh_node()

	wnode = nuke.thisNode()

	'IMPORTANTE: esta funcion crea la carpeta de render para escribir el historico'
	'y se sube la version del write antes de tirar render. Aqui no lo hace pq ya estamos'
	'en ejecucion y eso parece que bloquea los callbacks'

	

	render_path = mdl.shell( nuke.filename( wnode ) )

	log.debug( f'before render {render_path}' )


def afterRender():

	node = nuke.thisNode()

	render_path = mdl.shell( nuke.filename( node ) )

	hash_path = render_path.parent()( '.render_hash' )

	deps_hash = nk.script.deps_hash( node )

	hash_path.write( deps_hash )

	__mod__.Extra.refresh_node()

	log.debug( f'after render [{deps_hash}]' )




def autolabel():

	node = nuke.thisNode()

	path = nuke.value( 'file' )

	mode = 'PRERENDER' if node['prerender'].value() else 'RENDER'

	out = mdl.shell( path ).basename() if path else '---'

	return  nk.label( mode, 15  ) , nk.label(out)




class Extra:


	@mdl.clock.performance
	@nk.callback( 'onScriptSave' )
	def root_onScriptSave():

		nodes = nuke.allNodes("Write")

		for node in nodes:

			print( node.fullName() , nk.script.deps_hash( node ) )




	def refresh_node():

		if nk.EXECUTING:
			return

		node = nuke.thisNode()

		render_path = __mod__.Extra.autopath()

		print( f'Refresh write node: {render_path}')

		node['file'].setValue( render_path )



		deps_hash = nk.script.deps_hash( node )

		hash_path = render_path.parent()( '.render_hash' )

		GRAY = 1684301055
		GREEN = 562504191
		ORANGE = 3428256511
		RED = 4278190335

		if hash_path.isfile():

			'gray tile_color 1684301055'

			stored_deps_hash = hash_path.read().strip()

			# log.debug( f'stored hash  [{stored_deps_hash}]' )

			if deps_hash == stored_deps_hash:

				col = GREEN

			else:

				col = ORANGE

		else:

			col = GRAY
		

		node['tile_color'].setValue( col )





	def autopath():

		'[python {nk.render.autopath()}]'

		node = nuke.thisNode()

		script_path = nk.script.script_path() or nk.SANDBOX( 'untitled.nk' )

		render_root = script_path.parent()('render')

		prefix = script_path.tagname()


		bname = f'{prefix}_{node.name()}'
		if not node['prerender'].value():
			bname += '_v01'

		ext = nuke.value('file_type')
		if ext == 'jpeg': ext = 'jpg'

		if node.parent() != nuke.root():
			prefix += f'/{node.parent().name()}'


		if ext in 'mov mxf'.split():
			output_path = render_root( f'{prefix}/{bname}/{bname}.{ext}' )

		else:
			output_path = render_root( f'{prefix}/{bname}/{bname}.####.{ext}' )

		empty = True

		if output_path.parent().isdir():
			with os.scandir( output_path.parent() ) as content:
				for i in content:
					if i.is_file():
						empty = False
						break 

		if empty or node['overwrite'].value():
			output_path = output_path.last_version()

		else:
			output_path = output_path.new_version()

		# print( 55555 , nuke.thisKnob().name() ,  output_path )

		return output_path





