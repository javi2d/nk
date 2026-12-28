



'render task'

import logging
log = logging.getLogger(__name__)

import sys
import time
import os

import re

import nuke
import nukescripts

import mdl
import nk

import subprocess

import pprint

from contextlib import contextmanager



__mod__ = mdl.uberModule()


def activate():

	with nk.cmd.route( 'Nuke/Render' ):

		nk.cmd.add_separator()

		nk.cmd.add_command( 'Render in Foreground', lambda: __mod__.render_selected( bg = False ) , shortcut = 'ctrl+r' , shortcutContext = 2 )
		nk.cmd.add_command( 'Render in Background', lambda: __mod__.render_selected( bg = True  ) , shortcut = 'alt+r' , shortcutContext = 2 )


# 	nk.callback.add_callback( __mod__.render_addBeforeBackgroundRender , 'addBeforeBackgroundRender' )	


# def render_addBeforeBackgroundRender( context ):

# 	print( 1 , context )





########  ########  ##     ##    ##     ##  #######  ########  ######## 
##     ## ##     ##  ##   ##     ###   ### ##     ## ##     ## ##       
##     ## ##     ##   ## ##      #### #### ##     ## ##     ## ##       
########  ########     ###       ## ### ## ##     ## ##     ## ######   
##        ##   ##     ## ##      ##     ## ##     ## ##     ## ##       
##        ##    ##   ##   ##     ##     ## ##     ## ##     ## ##       
##        ##     ## ##     ##    ##     ##  #######  ########  ######## 



@contextmanager
def proxy_mode( mode ):

	'temporaly change proxy_mode for retrieve proxy paths'

	root = nuke.root()

	status = root.proxy()

	root.setProxy( mode )

	try:
		yield
	except:
		raise
	finally:
		'restore state'
		root.setProxy( status )







########  ######## ##    ## ########  ######## ######## 
##     ## ##       ###   ## ##     ## ##       ##     ##
##     ## ##       ####  ## ##     ## ##       ##     ##
########  ######   ## ## ## ##     ## ######   ######## 
##   ##   ##       ##  #### ##     ## ##       ##   ##  
##    ##  ##       ##   ### ##     ## ##       ##    ## 
##     ## ######## ##    ## ########  ######## ##     ##



def get_ranges_and_nodes():


	# with nuke.lastHitGroup():

	wnodes = []

	'hay que optimizar mismo nodo con diferentes rangos y mismos rangos'

	is_write_node = lambda n: n.Class() == 'Write' and not n['disable'].value()

	for node in reversed( nuke.selectedNodes( recursive=True ) ):

		ncls = node.Class()

		if ncls in [ 'FrameRange' , 'TimeClip' ]:

			wnode = node.input( 0 )

			if wnode and is_write_node(wnode):

				wnodes.append( ( wnode , node.frameRange() ) )

		elif ncls == 'Group':

			wnodes += [ ( n,n.frameRange() ) for n in node.nodes() if is_write_node(n) ] 

		elif ncls == 'Write':

			wnodes.append( ( node , node.frameRange() ) )


	combined_names = {}

	for n,r in wnodes:

		combined_names.setdefault( n.fullName() , nuke.FrameRanges() ).add( r )

	combined_ranges = {}

	for k,v in combined_names.items():

		v.compact()

		combined_ranges.setdefault( str(v) , [] ).append( k )


	return combined_ranges.items()



def render_selected( bg = False ):


	for frange , nodes in __mod__.get_ranges_and_nodes():

		wnodes = [ nuke.toNode( nn ) for nn in nodes ]

		'esto ya crea la carpeta de render'
		render_script = nk.export.archive_render_scripts( wnodes )

		rnodes = []

		for wnode in wnodes:

			path = nuke.filename( wnode )

			if not path:

				continue

			wnode.selectOnly()
				
			wnode['reload'].execute()

			rnode = nk.node.read_from_write( wnode , frange , last_version = False , duplicate = False )

			if rnode:

				rnodes.append( rnode )


		if bg:

			names = [ w.fullName() for w in wnodes ]

			cmd = nuke.EXE_PATH, '-t' , __file__ , render_script , ','.join( names ) , repr( frange )

			proc = subprocess.Popen( cmd )

			# limits = {
			# 	'maxThreads': 4,
			# 	'maxCache': 2048  # En megabytes (2 GB)
			# }


			# nuke.executeBackgroundNuke( nuke.EXE_PATH , wnodes , nuke.FrameRanges(frange) , views = ['main'] , limits = {} , continueOnError = True )



		else:


			nk.EXECUTING = True

			try:

				nuke.executeMultiple( wnodes , nuke.FrameRanges(frange) , continueOnError = True )

			finally:

				nk.EXECUTING = False		

			
			for node in rnodes + wnodes:

				node['reload'].execute()




######## ##     ## ########   #######  ########  ######## 
##        ##   ##  ##     ## ##     ## ##     ##    ##    
##         ## ##   ##     ## ##     ## ##     ##    ##    
######      ###    ########  ##     ## ########     ##    
##         ## ##   ##        ##     ## ##   ##      ##    
##        ##   ##  ##        ##     ## ##    ##     ##    
######## ##     ## ##         #######  ##     ##    ##    






def archive_render_scripts( wnodes ):

	sp = nk.script.script_path() or nk.SANDBOX( 'untitled.nk' )

	datestamp = mdl.clock.date_string()

	timestamp = mdl.clock.time_string()

	'salvado del script completo'

	tail = f'.history/{sp.tagname()}/script/{datestamp}/{timestamp}.{sp.basename()}'

	trg = sp.parent()( tail )

	trg.parent().mkdir()

	if not trg.isfile():

		nuke.scriptSaveToTemp( trg )

		log.info( f' @ nk.history.archive_render_script (save) ->\n\t{trg}\n'  )


	'salvado del script de render'

	tail = f'.history/{sp.tagname()}/render/{datestamp}/{timestamp}.{sp.basename()}'

	render_script = sp.parent()( tail )

	nk.script.export_dependencies(  render_script , *wnodes )	

	for wnode in wnodes:

		'salvado de los scripts individuales'

		rp = nk.node.filename( wnode )	

		tail = f'.history/{datestamp}_{timestamp}.{rp.tagname()}.nk'

		trg = rp.parent()( tail )

		if '.' in wnode.fullName():

			wnode = nuke.toNode( wnode.fullName().split('.')[0] )

		wnode.selectOnly()

		out = nuke.createNode( 'Output' )

		nk.script.export_dependencies( trg , out )

		nuke.delete( out )


	return render_script






































if __name__ == '__main__':

	nuke.scriptOpen( sys.argv[1] )


	node_names = sys.argv[2].split(',')


	print( node_names )

	sys.exit()



	wnodes = [ nuke.toNode(n) for n in node_names ]

	print( sys.argv )

	frange = nuke.FrameRanges( sys.argv[3][1:-1] )
	

	print( wnodes )
	print( frange )



	@nk.callback(  'afterFrameRender' )
	def worker_afterFrameRender():

		print( 'hello' , nuke.frame() )	

		# if nuke.frame() == 10:

		# 	sys.exit(0)



	@nk.callback(  'afterRender' )
	def worker_afterRender():

		print( 'Render complete' )

	nuke.executeMultiple( wnodes , frange , continueOnError = True )	


##      ##  #######  ########  ##    ## ######## ######## 
##  ##  ## ##     ## ##     ## ##   ##  ##       ##     ##
##  ##  ## ##     ## ##     ## ##  ##   ##       ##     ##
##  ##  ## ##     ## ########  #####    ######   ######## 
##  ##  ## ##     ## ##   ##   ##  ##   ##       ##   ##  
##  ##  ## ##     ## ##    ##  ##   ##  ##       ##    ## 
 ###  ###   #######  ##     ## ##    ## ######## ##     ##





def launch_taskbar( task ):

	def thread():

		with nk.task.delegated_taskbar( f'{task.path.basename()}' ) as TASKBAR:

			while 1:

				with task.write() as data:

					if TASKBAR.isCancelled():

						data.cancel = True

						return

				msg = f'{data.msg} ({data.done} of {data.total})' 

				TASKBAR.send( msg , data.done , data.total )

				time.sleep(1)

	mdl.mp.daemon( thread ).start()		





 #######  ##       ######## 
##     ## ##       ##     ##
##     ## ##       ##     ##
##     ## ##       ##     ##
##     ## ##       ##     ##
##     ## ##       ##     ##
 #######  ######## ######## 


def render_switch_node( switch ):

	'iterar por el switch cambiando los inputa y lanzar los writes'

	is_write_node = lambda n: n.Class() == 'Write' and not n['disable'].value()

	cur_value = switch['which'].value()

	for i in range( switch.inputs() ):

		wnode = switch.input( i )

		if wnode:

			switch['which'].setValue( i )

			if is_write_node( wnode ) :

				__mod__.render_node( wnode , frange = wnode.frameRange() , bg = bg  )

	node['which'].setValue( cur_value )	




##      ##  #######  ########  ##    ## ######## ########  
##  ##  ## ##     ## ##     ## ##   ##  ##       ##     ## 
##  ##  ## ##     ## ##     ## ##  ##   ##       ##     ## 
##  ##  ## ##     ## ########  #####    ######   ########  
##  ##  ## ##     ## ##   ##   ##  ##   ##       ##   ##   
##  ##  ## ##     ## ##    ##  ##   ##  ##       ##    ##  
 ###  ###   #######  ##     ## ##    ## ######## ##     ## 














