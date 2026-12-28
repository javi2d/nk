
import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import nuke
import nukescripts


import mdl
import nk

import importlib

import inspect

import types


RELOAD = None


'no podemos delegar en que los knobs de callback devuelven su knob.name, por ajemplo knobChanged pasa directo al knob que cambia'

__mod__ = mdl.uberModule()


def activate_tooldev( root , route = 'Nodes/Tools' , trg = None ):

	root =  mdl.shell( root , delegated = 1 ) 

	trg =  mdl.shell( trg , delegated = 1 ) if trg else None

	'fav'
	nk.add_favorite_dir( route , root )

	menu = nk.cmd.add_menu(  route , index = 0 , icon = 'VariableGroup.png' , tooltip = 'Tools' ) # 

	menu.clearMenu()

	with nk.cmd.route( route ):

		cmd = nk.cmd.add_command( '.', lambda: __mod__.activate_tooldev( root , route , trg  )  )

		__mod__.RELOAD = cmd

		nk.cmd.add_command( 'Export Tool ..', lambda: __mod__.export_tool( root )  )

		nk.cmd.add_command( 'Edit Code ..', lambda: nk.nscript.edit_ucls_code( nuke.selectedNode() )  )

		nk.cmd.add_command( 'Sync Code', lambda: __mod__.sync_code()  )

		nk.cmd.add_command( 'Publish Tool', lambda: __mod__.publish_tool( trg )  )

		nk.cmd.add_separator()

	nk.build_commands( root , route )








'Implementar knob defaults para que al exportar no guarde los valores actuales'


			


def export_tool( root ):

	node = nuke.selectedNode()

	node.selectOnly()

	assert node.Class() == 'Group' , 'Only groups allowed'

	'exportar un solo nodo y que sea un grupo'

	# mod = __mod__.get_module( node )
	
	mod = nk.nscript.user_module( node )

	tagroot = mdl.shell( mod.__file__ ).tagroot() if mod else None
	
	if not tagroot:

		path = nuke.getFilename( f'Export node {node.fullName()} as tool ...', '*.py', default = root + '/tool.cmd.py' , extension='.py' )

		if not path: return

		tagroot = mdl.shell( path ).tagroot()

	cmd_file = tagroot + '.cmd.py'
	nk_file = tagroot + '.nk'
	gizmo_file = tagroot + '.gizmo'

	mod_name = cmd_file.basename()

	'apply tag'

	knob = node.knob( nk.TAG )

	if not knob:

		knob = nuke.Text_Knob( nk.TAG , '' )
		node.addKnob( knob )

	knob.setFlag( nuke.DISABLED )
	knob.setFlag( nuke.ENDLINE )

	knob.setValue( mod_name.strip() )

	'archive'
	for path in ( cmd_file, nk_file, gizmo_file ):
		path.archive()

	'export'
	nk_file.write( __mod__.group_script() )
	gizmo_file.write( __mod__.gizmo_script() )


	'reload'
	# nk.dev.reload_pipeline()

	__mod__.RELOAD.invoke()


	log.debug( f' Exported tool: {cmd_file}' )




def sync_code():

	node = nuke.selectedNode()

	mod = nk.nscript.user_module( node )

	assert mod , f'Not found module on node {repr(node)}'

	log.debug( f'Syncing code from umod {mod.__file__} into {repr(node)}')

	knobs = [ knob for knob in node.allKnobs() if isinstance( knob , nuke.String_Knob ) ]

	chain = []

	for knob in knobs:

		kname = knob.name()

		cb = getattr( mod , kname , None )

		cmd = f'nk.umod.{kname}()'

		cur = knob.getText()

		if cb:

			if not cur:

				knob.setText( cmd )

				log.debug( f'Applied user callback to {kname} {knob}' )

		else:

			if cur == cmd:

				knob.setText( '' )

				log.debug( f'Removed user callback from {kname} {knob}' )




	# for knob in node.allKnobs():

	# 	if not isinstance( knob , ( nuke.Script_Knob, nuke.PythonKnob ) ):
	# 		continue

	# 	kname = knob.name()

	# 	cb = getattr( mod , kname , None )

	# 	cmd = f'nk.umod.{kname}()'

	# 	if cb:

	# 		if isinstance( knob , nuke.PythonKnob ):
	# 			knob.setText( cmd )

	# 		elif isinstance( knob , nuke.Script_Knob ):
	# 			knob.setCommand( cmd )

	# 		log.debug( f'Applied user callback to {kname}' )

	# 	else:

	# 		if isinstance( knob , nuke.PythonKnob ):

	# 			if knob.getText() == cmd:
	# 				knob.setText( '' )

	# 		elif isinstance( knob , nuke.Script_Knob ):
				
	# 			if knob.getText() == cmd:
	# 				knob.setCommand( '' )			









def publish_tool():


	'Si se exporta un gizmo directamente se copia la def actual'
	'actualizar la exportacion con la definicion actual y copiar a trg el resultado'

	pass





def group_script():

	script = nk.script.selection_to_script()

	active = False
	ingroup = False

	lines = []

	for line in script.splitlines():

		if line == 'Group {':

			active = True
			ingroup = True

		if line == '}':

			ingroup = False

		if ingroup:

			lstrip = line.strip()
			targets = 'name','selected','xpos','ypos'
			if lstrip.startswith( targets ):
				continue

		if active:
			lines.append( line )

	script = '\n'.join( lines )
	return script



def gizmo_script():

	script = __mod__.group_script().replace('Group {' , 'Gizmo {' , 1 )

	return script

























