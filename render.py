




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



if __name__ == '__main__' and not nuke.GUI:

	'Render worker process'

	basename = sys.argv[1]

	@nk.callback( 'afterFrameRender' )
	def worker_afterFrameRender():


		'Se hace asi pq asi los quicktimes actualizan los frames'

		worker_id = mdl.mp.process_id()

		with nk.render.task( basename ) as task:

			if not task: return

			task.workers[ worker_id ] = time.time()

			task.done += 1

			task.frame = nuke.frame()

			# log.info( f'{task.todo} {task.done} {task.total}')



	render_errors = []


	while 1:

		with nk.render.task( basename ) as task:

			if not task:

				log.warning( f'! No tasks available for {basename}' )
				break

			frange = task.get_frame_range()

			if not frange:

				log.info( f'! Already finished task : {basename}' )
				break


		'render'

		log.info( f'Render script -> {task.nuke_script}' )

		nuke.scriptOpen( task.nuke_script )
		wnode = nuke.toNode( task.wnode_name )	

		nuke.executeMultiple( ( wnode, ) , frange , continueOnError = False )


	sys.exit()		





def __call__( self , *args , **kwargs  ):

	__mod__.render( *args , **kwargs  )



RENDER_DATA_PATH = nk.TEMP( 'render.data' )


__mod__ = mdl.uber.uberModule()


########    ###     ######  ##    ##    ########     ###    ########    ###    
   ##      ## ##   ##    ## ##   ##     ##     ##   ## ##      ##      ## ##   
   ##     ##   ##  ##       ##  ##      ##     ##  ##   ##     ##     ##   ##  
   ##    ##     ##  ######  #####       ##     ## ##     ##    ##    ##     ## 
   ##    #########       ## ##  ##      ##     ## #########    ##    ######### 
   ##    ##     ## ##    ## ##   ##     ##     ## ##     ##    ##    ##     ## 
   ##    ##     ##  ######  ##    ##    ########  ##     ##    ##    ##     ## 



@contextmanager
def tasks():

	with __mod__.RENDER_DATA_PATH.data() as TASKS:
		yield TASKS


@contextmanager
def task( basename ):

	with __mod__.tasks() as TASKS:
		task = TASKS.get( basename , None )
		yield task





##      ##  #######  ########  ##    ## ######## ########  
##  ##  ## ##     ## ##     ## ##   ##  ##       ##     ## 
##  ##  ## ##     ## ##     ## ##  ##   ##       ##     ## 
##  ##  ## ##     ## ########  #####    ######   ########  
##  ##  ## ##     ## ##   ##   ##  ##   ##       ##   ##   
##  ##  ## ##     ## ##    ##  ##   ##  ##       ##    ##  
 ###  ###   #######  ##     ## ##    ## ######## ##     ## 






def launch_subprocess( basename ):

	'separamos esta funcion para utilizarla tb en lanzar nuevos workers'


	'launch subprocess for render_task'

	script = mdl.shell('render.py')

	args =  [ nuke.EXE_PATH , '-ti' , script , basename ]
	

	close = False if mdl.DEVMODE else True

	mdl.mp.sp_system( args , close = close )

	log.info( f'+ Render Worker: {args}' )










########    ###     ######  ##    ## 
   ##      ## ##   ##    ## ##   ##  
   ##     ##   ##  ##       ##  ##   
   ##    ##     ##  ######  #####    
   ##    #########       ## ##  ##   
   ##    ##     ## ##    ## ##   ##  
   ##    ##     ##  ######  ##    ## 


class RenderTask:

	def __repr__( self ):

		return pprint.pformat( vars(self) , indent=1, width=100, depth=None, compact=True, sort_dicts=False )


	def __init__( self , wnode , frange , render_script ):

		
		'inicializacion de la tarea'

		# self.render_path = nk.node.filename( wnode )

		self.basename = nk.node.filename( wnode ).normalize_padding().basename()

		self.wnode_name = wnode.name()

		self.nuke_script = render_script # or nk.script.script_path()

		self.todo = list( frange )

		self.done = 0

		self.total = len( self.todo )

		self.workers = {}

		self.frame = 0

		'register task'

		with nk.render.tasks() as TASKS:

			'do cleanup here'

			cur_task = TASKS.get( self.basename , None )

			if cur_task and cur_task.done != cur_task.total:

				if not nuke.ask( f'Overwrite render task for {self.basename}?'):
					return

			TASKS[ self.basename ] = self			


		self.taskbar()

		__mod__.launch_subprocess( self.basename )		


	def get_frame_range( self ):

		if self.todo:

			is_movie = self.basename.split('.')[-1] in 'mov mp4 mxf avi'.split()


			if is_movie:

				ff , lf = self.todo[0] , self.todo[-1]
				self.todo[:] = []

			else:

				ff = lf = self.todo.pop(0)

			return nuke.FrameRanges( f'{ff}-{lf}')

		else:

			return None




	# @contextmanager
	# def tasks( self ):

	# 	with __mod__.RENDER_DATA_PATH.data() as TASKS:
			
	# 		yield TASKS



	def taskbar( self  ):

		'En este caso es el taskbar, que esta en el proceso principal, de gestionar las tareas'
		'Cada render tiene su propio taskbar  render_path'

		# render_path = mdl.shell( render_path )

		def taskbar_thread( self = self  ):


			with nk.taskbar.delegated_taskbar( 'Render' ) as TASKBAR:


				TASKBAR.send( 'Finding readers' , 0 , 100 )

				READERS = []

				for rnode in [ n for n in nuke.allNodes() if n.Class() == 'Read']:

					fn = nk.node.filename( rnode )

					if fn and fn.basename() == self.basename:

						READERS.append( rnode )		


				while 1:

					'get data info'
					with nk.render.tasks() as TASKS:

						'delete task and exit'

						if TASKBAR.isCancelled():
							del TASKS[ self.basename ]
							break	


						task = TASKS.get( self.basename , None )

						if not task:
							break


						'cleanup'

						if task.done == task.total:

							del TASKS[ self.basename ]
							
							'post render'

							def refresh_readers():

								for n in READERS:

									nk.node.reload( n )

									n['label'].setValue('')

							nuke.executeInMainThread( refresh_readers )

							break


					workers = [ i for i in task.workers.values() if ( time.time() - i ) < 10 ] 

					bname = self.basename % task.frame  if '%' in self.basename else self.basename

					msg = f'{bname} ({task.done} of {task.total}) x {len(workers)} : ' 

					TASKBAR.send( msg , task.done , task.total )


					def refresh_readers():

						percent = task.done*100//task.total

						for n in READERS:

							n['label'].setValue( nk.label( f'{percent}%' , 8 , 'red' , bold = True  ) )

					nuke.executeInMainThread( refresh_readers )

					time.sleep(.5)


				print( 'end of render' , self.basename )


		mdl.mp.delegated_daemon( self.basename , taskbar_thread  )















##          ###    ##     ## ##    ##  ######  ##     ## ######## ########   ######  
##         ## ##   ##     ## ###   ## ##    ## ##     ## ##       ##     ## ##    ## 
##        ##   ##  ##     ## ####  ## ##       ##     ## ##       ##     ## ##       
##       ##     ## ##     ## ## ## ## ##       ######### ######   ########   ######  
##       ######### ##     ## ##  #### ##       ##     ## ##       ##   ##         ## 
##       ##     ## ##     ## ##   ### ##    ## ##     ## ##       ##    ##  ##    ## 
######## ##     ##  #######  ##    ##  ######  ##     ## ######## ##     ##  ######  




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





def render_node( node , proxy_mode = False , bg_mode = False , frange = None ):


	
	ncls = node.Class()

	if ncls in [ 'FrameRange' , 'TimeClip' ]:

		wnode = node.input( 0 )

		if wnode and wnode.Class() == 'Write' and not wnode['disable'].value():		

			__mod__.render_node( wnode , proxy_mode , bg_mode , frange = node.frameRange() )	


	elif ncls == 'Switch':

		'iterar por el switch cambiando los inputa y lanzar los writes'

		cur_value = node['which'].value()

		for i in range( node.inputs() ):

			wnode = node.input( i )

			if wnode and wnode.Class() == 'Write' and not wnode['disable'].value():

				node['which'].setValue( i )

				__mod__.render_node( wnode , proxy_mode , bg_mode )


		node['which'].setValue( cur_value )		


	elif ncls == 'Read':


		'Lanza otro worker si la tarea existe'

		path = nk.node.filename( node )

		__mod__.launch_subprocess( path.basename() )

		
	elif ncls == 'Write':

		with nk.render.proxy_mode( proxy_mode ):

			nk.node.reload( node )

			nuke.scriptSave()

			render_script = nk.history.archive_render_script( node )
			
			path = nk.node.filename( node )

			frange = frange or node.frameRange()

			reader = nk.read.create_future_reader( node , frange )

			'touch render folder'
			path.parent().mkdir( touch = True )

			if bg_mode:

				'background render'
				__mod__.RenderTask( node , frange , render_script )

			else:

				'foreground render'
				# nuke.execute( node , frange.first() , frange.last()  , continueOnError = True )		

				franges = nuke.FrameRanges( f'{frange.first()}-{frange.last()}' )
				
				nuke.executeMultiple( ( node, ) , franges , continueOnError = True )

				reader['reload'].execute()

			return reader


