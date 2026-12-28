

'logging'
import logging
log = logging.getLogger(__name__)

import mdl
import nuke
import nk

import os
import sys
import time


__mod__ = mdl.uberModule()


	
 ######   ######## ##    ## ######## ########  ####  ######  
##    ##  ##       ###   ## ##       ##     ##  ##  ##    ## 
##        ##       ####  ## ##       ##     ##  ##  ##       
##   #### ######   ## ## ## ######   ########   ##  ##       
##    ##  ##       ##  #### ##       ##   ##    ##  ##       
##    ##  ##       ##   ### ##       ##    ##   ##  ##    ## 
 ######   ######## ##    ## ######## ##     ## ####  ######  


if nuke.GUI:

	@nk.callback(  'onUserCreate' , '*' )
	def global_onUserCreate():
		'Se ejecuta justo despues de que los knobs toman sus valores por defecto (incluidos los definidos por knobDefault) y antes de onCreate.'
		pass

	# @mdl.clock.performance
	@nk.callback(  'onCreate' , '*' )
	def global_onCreate():
		pass





# @mdl.clock.performance
def generic_callback( cbname , *args , **kwargs ):


	'Mirar que hacen las tools aqui, cambiar las tools a NK_TOOL_TAG'

	ncls = nuke.thisClass()
	node = nuke.thisNode()

	kname = nuke.thisKnob().name() if cbname == 'knobChanged' else ''

	try:
		repr( node )

	except:
		return
		log.debug( f' IGNORED CALLBACK -> {ncls}.{cbname} {kname}\n' )


	'Filtering'

	if cbname == 'knobChanged' and nk.callback.filter_knobChanged():
		return

	if cbname == 'autolabel' and nuke.executing():
		return

	# print( isinstance(node, nuke.Node) and node.locked() )

	'?'
	if isinstance(node, nuke.Node) and node.locked(): 
		return



	active_ucls = nk.nscript.get_active_user_class( node )

	ucls = active_ucls or nk.nscript.get_ucls_value( node ) or ( ncls + '.py' )



	'FOCUS: El objetivo de esta funcion es recopilar los callbacks asociados a un userNode'

	# print( ncls , ucls )

	if cbname == 'onCreate' and ucls in nk.USER_NODES:

		nk.nscript.build_node( node , ucls )


	'eval callbacks'

	callbacks = nk.callback.collect_callbacks(  ucls , cbname )

	res = None

	if callbacks:

		results = [ cb( *args , **kwargs ) for cb in callbacks ]
		results = [ r for r in results if r != None ] or [ None ]

		if cbname == 'autolabel':
			res = nk.label.build_autolabel( results )		
		else:
			res = results[-1]


	return res
			


