





import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts

import mdl
import nk

from contextlib import contextmanager


# def __call__( self , proc ):

# 	return __mod__.taskbar( proc )


THREAD_LOCKS = {}


__mod__ = mdl.uber.uberModule()





########  ######## ##       ########  ######      ###    ######## ######## ########  
##     ## ##       ##       ##       ##    ##    ## ##      ##    ##       ##     ## 
##     ## ##       ##       ##       ##         ##   ##     ##    ##       ##     ## 
##     ## ######   ##       ######   ##   #### ##     ##    ##    ######   ##     ## 
##     ## ##       ##       ##       ##    ##  #########    ##    ##       ##     ## 
##     ## ##       ##       ##       ##    ##  ##     ##    ##    ##       ##     ## 
########  ######## ######## ########  ######   ##     ##    ##    ######## ########  



@contextmanager
def delegated_taskbar( label ):

	class Proxy(object):

		def __init__(self,label):  #
			
			self.label = str( label )
			self.taskbar = nuke.ProgressTask( self.label )
			
			self.taskbar.setMessage( 'idle' )
			self.taskbar.setProgress( 0 )

			self.counter = 0

		def send( self, msg, index = None , total = None ):

			self.taskbar.setMessage( msg )
			
			if index == None and total == None:

				self.counter += 1

				percent = self.counter%100
				self.taskbar.setProgress( int( percent ) )
	
			elif total == None:

				self.taskbar.setProgress( int( index ) )

			else:

				percent = int( index*100/total )	
				self.taskbar.setProgress( percent )

		def isCancelled( self ):

			if self.taskbar.isCancelled():
				#del self.taskbar
				return True
			else:
				return False

	try:
		proxy = Proxy( label )
		yield proxy
	except:
		raise
	finally:
		del proxy.taskbar
		del proxy











# def taskbar( label ):

# 	def decorator( proc ):

# 		def thread():

# 			with __mod__.delegated_taskbar( label ) as TASKBAR:

# 				TASKBAR.send( 'idle' , 0 , 100 )

# 				'iterador'

# 				res = proc( TASKBAR , label )
 				
# 				for msg,idx,total in res:

# 					with mdl.mp.LOCK:

# 						TASKBAR.send( msg , idx , total )

# 		mdl.mp.delegated_daemon( f'{label}' , thread  )
		
# 		return proc

# 	return decorator







# ########    ###     ######  ##    ## ########     ###    ########  
#    ##      ## ##   ##    ## ##   ##  ##     ##   ## ##   ##     ## 
#    ##     ##   ##  ##       ##  ##   ##     ##  ##   ##  ##     ## 
#    ##    ##     ##  ######  #####    ########  ##     ## ########  
#    ##    #########       ## ##  ##   ##     ## ######### ##   ##   
#    ##    ##     ## ##    ## ##   ##  ##     ## ##     ## ##    ##  
#    ##    ##     ##  ######  ##    ## ########  ##     ## ##     ## 

# 'Lanza una funcion (generador ) controlada y monitorizada por un taskbar'

# def taskbar( proc ):



# 	def thread( proc = proc ):

# 		with __mod__.delegated_taskbar( proc.__name__ ) as taskbar:

# 			taskbar.send( 'idle' , 0 , 100 )

# 			'iterator consumer'
# 			for result in proc( taskbar ):

# 				if taskbar.isCancelled():
# 					break

# 				msg , done , total = result

# 				with mdl.mp.LOCK:
# 					taskbar.send( msg , done , total )

# 			print( '<< task thread' )

# 	return mdl.mp.delegated_daemon( proc.__name__ , thread  )	

