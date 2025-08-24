
import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts


import mdl
import nk

from contextlib import contextmanager


TASKS = {}

THREADS = {}


def __call__( self, *args , **kwargs ):

	return __mod__.SyncTask( *args , **kwargs )


__mod__ = mdl.uber.uberModule()


def sync_reader( node , trg , date_folder = True , workers = 3 ):

	trg = mdl.shell( trg , delegated = True )

	trg = trg( mdl.clock.date_string() if date_folder else '' )

	pattern = nk.node.filename( node )
	frames = nk.node.frames( node )

	
	if len( frames ) > 1:
		trg = trg( pattern.tagname() )	

	'task'

	trg.mkdir()
	
	couples = [ ( frame , trg( frame.basename() ) ) for frame in frames ]
	
	nk.sync( 'SyncReader' , couples ).start( workers )	




class SyncTask:


	@contextmanager
	def tasks( self ):

		with mdl.mp.LOCK:
			
			tasks = __mod__.TASKS.setdefault( self.key , [] )
			yield tasks			


	@contextmanager
	def workers( self ):

		with mdl.mp.LOCK:
			
			workers = __mod__.THREADS.setdefault( self.key , [] )
			yield workers	


	def __init__( self , key , todo , post = None ):

		self.key = key

		self.todo = todo
		self.total = len( self.todo )
		self.done = 0

		self.active = None

		self.hash = hash( ( self.key , tuple( self.todo ) ) )

		self.post = post


		'create folders'

		# pars = set( [ couple[1].parent() for couple in self.todo ] )
		# [ p.mkdir() for p in pars ]


		'register task'

		with self.tasks() as TASKS:

			'cleanup'

			TASKS[:] = [ t for t in TASKS if t.total > self.done and t.hash != self.hash ]
			
			TASKS.append( self )	


		# mdl.debug()

		'launch taskbar'

		self.taskbar()


	def start( self , workers = 1 ):

		'start workers'

		with self.workers() as WORKERS:
	
			WORKERS[:] = [ t for t in WORKERS if t.is_alive() ]

			alive_workers = len( WORKERS )

			diff = workers - alive_workers

			if diff > 0:

				for i in range( diff ):			

					t = mdl.mp.daemon(  self.worker )

					WORKERS.append( t )	

					t.start()

					log.debug( 'Sync starting worker')


	def taskbar( self ):

		def taskbar_thread( self = self ):

			with nk.taskbar.delegated_taskbar( self.key ) as TASKBAR:

				TASKBAR.send( f'{self.key} ...' , 0 , 100 )

				while 1:

					with self.tasks() as TASKS:

						if TASKBAR.isCancelled():
							
							TASKS[:] = []
							break				

						alive = [ t for t in TASKS if t.total > t.done ]

						if not alive:
							break


					todo = sum( [ ( t.total - t.done ) for t in alive ] )
					total = sum( [ t.total for t in alive ] )

					src = alive[0].active

					done =  total - todo

					msg = f'{len(alive)} x ({done} of {total}) {src}'

					TASKBAR.send( msg , done , total  )

					time.sleep( .5 )


		'launch taskbar'			

		mdl.mp.delegated_thread( self.key , taskbar_thread  )



					
	def worker( self ):

		'worker loop body'

		while 1:

			with self.tasks() as TASKS:

				tasks = [ t for t in TASKS if t.todo ]

				if not tasks: return

				task = tasks[0]

				todo = task.todo.pop(0)

				trg = mdl.shell( todo[1] )

				self.active = trg.basename()

				trg.parent().mkdir()


			try:

				'worker unit'

				self.proc( todo )

			except:

				raise

			finally:
			
				with self.tasks() as TASKS:

					task.done += 1
					
					if task.total == task.done and self.post:
						
						'do post task'

						# self.post()

						nuke.executeInMainThread( self.post )



	def proc( self, todo ):

		src = mdl.shell( todo[0] )
		trg = mdl.shell( todo[1] )

		'Copy operation'

		if not src.exists():

			log.info( f'copy\n\t x {src}\n\t ? {trg}' )
			return

		if trg.exists():

			if src.mtime() == trg.mtime():

				log.info( f'copy\n\t = {src}\n\t ? {trg}' )
				return

			if src.mtime() < trg.mtime():

				log.info( f'copy\n\t ! {src}\n\t < {trg}' )
				return


		log.info( f'>> copy\n\t  {src}\n\t + {trg}' )	
		src.cp( trg )







