

'Extension functions'

import logging
log = logging.getLogger(__name__)

import sys
import time

import nuke
import nukescripts

import mdl
import nk

from contextlib import contextmanager

import subprocess

__mod__ = mdl.uberModule()


########    ###     ######  ##    ## ########     ###    ########  
   ##      ## ##   ##    ## ##   ##  ##     ##   ## ##   ##     ## 
   ##     ##   ##  ##       ##  ##   ##     ##  ##   ##  ##     ## 
   ##    ##     ##  ######  #####    ########  ##     ## ########  
   ##    #########       ## ##  ##   ##     ## ######### ##   ##   
   ##    ##     ## ##    ## ##   ##  ##     ## ##     ## ##    ##  
   ##    ##     ##  ######  ##    ## ########  ##     ## ##     ## 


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








