

'logging'
import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import nuke
import mdl
import nk


TIMELOG = mdl.data.JSON_Database(  nk.HOME( 'timelog.json' ) )



__mod__ = mdl.uberModule()



@nk.callback( 'onCreate' , 'Root' )
def root_onCreate():


	print( 454545 )


	nk.script.fix_brackets()


@nk.callback( 'autoSaveFilter' )
def global_timelog( autosave ):

	p = nuke.toNode('preferences')

	script_path = nk.script.script_path() or '.autosave'

	with TIMELOG.write() as data:

		data.setdefault( script_path , 0 )

		data[script_path] += p['AutoSaveTime'].value()

	return autosave



@nk.callback( 'dropData')
def global_dropData( mimeType, text ):

	# print( mimeType , text )

	# Verificamos si lo que se ha soltado es un archivo con nuestra extensión o ruta deseada
	if text.endswith(".custom"):
		print(f"¡Archivo personalizado detectado mediante drag & drop!: {text}")
		
		# Aquí puedes realizar la lógica que desees (crear nodos específicos, leer datos, etc.)
		# newNode = nuke.createNode("NoOp")
		# newNode['label'].setValue(text)
		
		# Retornamos True para indicar que hemos manejado el evento y Nuke no debe hacer nada más
		return True
		
	# Retornamos False para que Nuke u otros callbacks procesen cualquier otra cosa normal
	return False

