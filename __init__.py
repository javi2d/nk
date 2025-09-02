
'logging'
import logging
log = logging.getLogger(__name__)


import os
import sys
import time

from contextlib import contextmanager

import nuke
import mdl
import nk

import __main__


######## ##    ## ##     ## 
##       ###   ## ##     ## 
##       ####  ## ##     ## 
######   ## ## ## ##     ## 
##       ##  ####  ##   ##  
##       ##   ###   ## ##   
######## ##    ##    ###    


'DEVMODE'

mdl.set_devmode( getattr( __main__ , 'NK_DEVMODE' , False  ) )


'GLOBAL VARIABLES'

nk.HOME  = mdl.shell('$HOME/.nuke')

nk.LOCAL = mdl.shell(  getattr( __main__ , 'NK_LOCAL' ,  nk.HOME  ) ).mkdir()

nk.USER = getattr( __main__ , 'NK_USER' ,  mdl.mp.hostname()  )

nk.TEMP = mdl.shell(  getattr( __main__ , 'NK_TEMP' ,  nk.LOCAL( '@temp' )  ) ).mkdir() 

# os.environ["NUKE_DISK_CACHE"] = nk.TEMP('diskcache').mkdir()
# os.environ["NUKE_TEMP_DIR"] = nk.TEMP('temp').mkdir()


'FRAME SERVER'

os.environ["NUKE_DISABLE_FRAMESERVER"] = "1"
logging.getLogger('Hiero').setLevel( logging.INFO )


nk.USER_DATA  = nk.TEMP( f'user.data' )

nk.LOCALIZE_TAG = '@localize'

nk.HISTORY_TAG = 'history'

nk.ROOT_OFFLINE = True

nk.ROOT_LAPSE = time.time()

nk.BUILDING = False

nk.READERS = 'Read ReadGeo2 GeoImport1 Camera3 Camera4 DeepRead1 AudioRead1'.split()

nk.AUTOLABEL = True


''
nk.USER_CALLBACKS = {}

'ncls with path'
nk.USER_CLASSES = {}


nk.SEP_NAME = 'END_OF_USER_KNOBS'

nk.USER_PANELS = {}

nk.ACTIVE_UCLS = None



 ######  ########    ###    ########  ######## ##     ## ########  
##    ##    ##      ## ##   ##     ##    ##    ##     ## ##     ## 
##          ##     ##   ##  ##     ##    ##    ##     ## ##     ## 
 ######     ##    ##     ## ########     ##    ##     ## ########  
      ##    ##    ######### ##   ##      ##    ##     ## ##        
##    ##    ##    ##     ## ##    ##     ##    ##     ## ##        
 ######     ##    ##     ## ##     ##    ##     #######  ##      


# def scan_plugins( path ):

# 	'recursively add folders to nuke plugin path'

# 	path = mdl.shell( path , delegated = 1 )
	
# 	for P,D,F in path.walk():

# 		if P('*.gizmo').glob() or P('*.png').glob(): 
# 			nuke.pluginAddPath( P )



  
nuke.pluginAddPath( mdl.shell( './startup' ) )


nk.INIT_CHAIN = []
nk.MENU_CHAIN = []


'@init decorator'

def on_init( func = None ):

	if func:
		nk.INIT_CHAIN.append( func )
		return func
	
	else:
		
		[ cb() for cb in nk.INIT_CHAIN ] 


'@menu decorator'

def on_menu( func = None ):


	if func:
		nk.MENU_CHAIN.append( func )
		return func
	
	else:
		[ cb() for cb in nk.MENU_CHAIN ] 	



##     ##  #######  ########  ##     ## ##       ########  ######  
###   ### ##     ## ##     ## ##     ## ##       ##       ##    ## 
#### #### ##     ## ##     ## ##     ## ##       ##       ##       
## ### ## ##     ## ##     ## ##     ## ##       ######    ######  
##     ## ##     ## ##     ## ##     ## ##       ##             ## 
##     ## ##     ## ##     ## ##     ## ##       ##       ##    ## 
##     ##  #######  ########   #######  ######## ########  ######  



from . import ( 

	callback,
	nscript,
	sync,
	localize,

	node,
	ocio,
	read,
	
	render,
	script,
	pipeline,

	utils,
	pyside,

	)


if nuke.GUI:
	
	from . import (

	cmd,
	label, 
	history,
	taskbar,

	)










