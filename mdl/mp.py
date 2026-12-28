



import logging
log = logging.getLogger(__name__)

import sys
import os

sys.path.append( os.path.dirname( os.path.dirname( __file__) ) )

import mdl

import time


import socket

import subprocess

from contextlib import contextmanager

from concurrent.futures import ThreadPoolExecutor


import shlex

'Worker Process'

import threading
LOCK = threading.RLock()

MAIN_THREAD = threading.current_thread()

DELEGATED_THREADS = {} 

ACTIVE_THREADS = {}


__mod__ = mdl.uberModule()



def pool( workers = 3 , label = '' ,  ):

	return ThreadPoolExecutor( max_workers=workers, thread_name_prefix=label )



'IDS'

def hostname( normalize = True ):
	hostname = socket.gethostname()
	if normalize:
		hostname = hostname.split('.')[0].upper()
	return hostname


def pid():

	# return '%s.%s' % ( __mod__.hostname() ,   )

	return str( os.getpid() )


def thread_id():

	return str( threading.currentThread().ident )



def unique_id():

	return ( __mod__.hostname() , __mod__.pid() , __mod__.thread_id() )



'UTILS'

def daemon_print( msg ):

	def thread( msg ):
		with __mod__.LOCK:
			print(msg)

	__mod__.daemon( thread , msg ).start()


def current_thread():

	return threading.current_thread()


def is_main_thread():

	return threading.current_thread() == __mod__.MAIN_THREAD









'THREADS'

######## ##     ## ########  ########    ###    ########   ######  
   ##    ##     ## ##     ## ##         ## ##   ##     ## ##    ## 
   ##    ##     ## ##     ## ##        ##   ##  ##     ## ##       
   ##    ######### ########  ######   ##     ## ##     ##  ######  
   ##    ##     ## ##   ##   ##       ######### ##     ##       ## 
   ##    ##     ## ##    ##  ##       ##     ## ##     ## ##    ## 
   ##    ##     ## ##     ## ######## ##     ## ########   ######  


def thread_info():

	threads = [ t.name for t in threading.enumerate() ]
	log.info( f'Thread Info: {threads}')




def thread( fun , *args , **kwargs ):

	thread = threading.Thread( None , fun , args = args , kwargs = kwargs )
	thread.name = fun.__name__

	#alive_instances = [ t for t in threading.enumerate() if t.name == label ]
	# log.info ('+ THREAD %r [ %s ]' % ( thread.name , len( threading.enumerate() ) ) )

	return thread




'DELEGATED THREADS'

'Solo arranca un nuevo thread si no hay otro corriendo'

def delegated_thread( label , fun , *args , **kwargs ):

	thread = __mod__.DELEGATED_THREADS.get( label , None ) 

	if not thread or not thread.is_alive():

		thread = __mod__.thread( fun , *args , **kwargs )
		__mod__.DELEGATED_THREADS[ label ] = thread

		log.info( f'>> starting delegated thread {label} ( {len( threading.enumerate() )} threads running already )')

		thread.start()

	return thread




def daemon_start( fun ):

	__mod__.daemon( fun ).start()

	return fun




def daemon( *args , **kwargs ):

	thread = __mod__.thread( *args , **kwargs )
	thread.daemon = True

	return thread




def delegated_daemon( label , fun , *args , **kwargs ):

	daemon = __mod__.DELEGATED_THREADS.get( label , None ) 

	if not daemon or not daemon.is_alive():

		daemon = __mod__.daemon( fun , *args , **kwargs )
		__mod__.DELEGATED_THREADS[ label ] = daemon

		log.debug( f'>> starting delegated daemon {label} ( {len( threading.enumerate() )} threads running already )')

		daemon.start()

	return daemon



def timer( interval , fun , *args , **kwargs ):

	thread = threading.Timer( interval , fun , args = args , kwargs = kwargs  )
	thread.daemon = True
	
	thread.name = fun.__name__

	# log.info ('+ TIMER %r [ %s ]' % ( thread.name , len( threading.enumerate() ) ) )

	return thread



def delegated_timer( label , interval , fun , *args , **kwargs ):

	timer = __mod__.DELEGATED_THREADS.get( label , None ) 

	if not timer or not timer.is_alive():

		timer = __mod__.timer( interval , fun , *args , **kwargs )
		__mod__.DELEGATED_THREADS[ label ] = timer

		log.info( f'>> starting delegated timer {label} ( {len( threading.enumerate() )} threads running already )')

		timer.start()

	return timer





 ######  ##     ## ########  ########  ########   #######   ######  
##    ## ##     ## ##     ## ##     ## ##     ## ##     ## ##    ## 
##       ##     ## ##     ## ##     ## ##     ## ##     ## ##       
 ######  ##     ## ########  ########  ########  ##     ## ##       
      ## ##     ## ##     ## ##        ##   ##   ##     ## ##       
##    ## ##     ## ##     ## ##        ##    ##  ##     ## ##    ## 
 ######   #######  ########  ##        ##     ##  #######   ######  



def sp_popen( args  ):

	'run in parallel'

	cmd = list(  args )

	__mod__.log.info( 'mdl.mp.sp_popen (subprocess.Popen) >> %s' % repr( cmd ) )

	proc = subprocess.Popen( cmd , bufsize = 1 , stdout = sys.stdout , stderr = sys.stderr  )			

	return proc




def sp_system( args , close = False ):

	'run in external cmd console'

	head = 'start cmd /c ' if close else 'start cmd /k '

	cmdline = subprocess.list2cmdline( list(args) )

	cmd = f'{head} {cmdline}'

	__mod__.log.info( 'mdl.mp.sp_system (os.system) >> %s' % repr( cmd ) )
	
	res = os.system( cmd )

	return res




def sp_run( cmd , close = False  ):

	'run in external cmd console'

	close = '/c' if close else '/k' 

	args = ['start', 'cmd' , close , cmd ]

	subprocess.run( args , shell=True)





