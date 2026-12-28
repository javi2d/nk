


import logging
log = logging.getLogger(__name__)

import os

import nuke
import nk
import mdl

import time


'History'

HISTORY_TAG = '.history'

__mod__ = mdl.uberModule()


def activate():

	nk.callback.add_callback( __mod__.root_onScriptSave , 'onScriptSave' )
	
	nk.callback.add_callback( __mod__.root_autoSaveFilter , 'autoSaveFilter' )

	nk.callback.add_callback( __mod__.global_dropData , 'dropData' )


######## ##     ## ######## ##    ## ########  ######  
##       ##     ## ##       ###   ##    ##    ##    ## 
##       ##     ## ##       ####  ##    ##    ##       
######   ##     ## ######   ## ## ##    ##     ######  
##        ##   ##  ##       ##  ####    ##          ## 
##         ## ##   ##       ##   ###    ##    ##    ## 
########    ###    ######## ##    ##    ##     ######  



def global_dropData( mimeType, text ):

	'hacerlo con la variable de HISTORY_TAG'

	if f'/{__mod__.HISTORY_TAG}/' in text:
		
		nk.script.import_nodes( text )

		'event handled'
		return True
	
	'event unhandled'
	# Retornamos False para que Nuke u otros callbacks procesen cualquier otra cosa normal
	return False



def root_onScriptSave():
	
	'Esto se evalua antes de salvar el archivo'
	
	'archive'
	if nuke.root().modified():

		__mod__.archive_script()



def root_autoSaveFilter( autosave_path ):

	if nuke.GUI:

		'archive, move .autosave to history folder'
		__mod__.archive_autosave( autosave_path )
		
		return autosave_path	




   ###    ########   ######  ##     ## #### ##     ## ######## 
  ## ##   ##     ## ##    ## ##     ##  ##  ##     ## ##       
 ##   ##  ##     ## ##       ##     ##  ##  ##     ## ##       
##     ## ########  ##       #########  ##  ##     ## ######   
######### ##   ##   ##       ##     ##  ##   ##   ##  ##       
##     ## ##    ##  ##    ## ##     ##  ##    ## ##   ##       
##     ## ##     ##  ######  ##     ## ####    ###    ######## 



def get_path_tail( script_path , name ):

	script_path = mdl.shell( script_path , delegated = 1 )

	return tail


def archive_autosave( autosave_path ):

	sp = mdl.shell( autosave_path , delegated = 1  )

	if sp.isfile():

		tail = f'.history/script/{sp.tagname()}/{sp.datestamp()}/{sp.timestamp()}.{sp.basename()}'

		trg = sp.parent()( tail )

		sp.rep( trg )

		log.info( f' @ nk.history.archive_script ( .autosave ) ->\n\t{trg}\n'  )

		return trg



def archive_script():

	sp = nk.script.script_path()

	if sp and sp.isfile():

		tail = f'.history/script/{sp.tagname()}/{sp.datestamp()}/{sp.timestamp()}.{sp.basename()}'

		trg = sp.parent()( tail )

		sp.cp( trg )

		log.info( f' @ nk.history.archive_script ( .nk ) ->\n\t{trg}\n'  )

		return trg		




##        #######     ###    ########  
##       ##     ##   ## ##   ##     ## 
##       ##     ##  ##   ##  ##     ## 
##       ##     ## ##     ## ##     ## 
##       ##     ## ######### ##     ## 
##       ##     ## ##     ## ##     ## 
########  #######  ##     ## ########  


def history_menu():

	'escanea las carpetas del historico del script y del render seleccionado'
	'crea un menu con pyside para seleccionar '


	menu = QtWidgets.QMenu()

	menu.addAction("Crear Blur", lambda: nuke.createNode("Blur"))
	menu.addAction("Crear Grade", lambda: nuke.createNode("Grade"))

	menu.addSeparator()

	menu.addAction("Hola", lambda: print("Hola"))

	# mostrar bajo el cursor
	menu.exec_( QtGui.QCursor.pos() )


