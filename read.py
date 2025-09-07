




import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import mdl
import nuke
import nk
import ast

import nukescripts

from contextlib import contextmanager


__mod__ = mdl.uber.uberModule()



def create_image_reader( pattern , inpanel = True ):

	path = mdl.shell( nuke.stripFrameRange( pattern ) )

	cspace = nk.ocio.parse_colorspace( path.basename() )

	# mdl.debug()

	if cspace == 'default':

		cspace = 0

	params = 'file {%s} colorspace {%s}' % ( pattern , cspace )

	n = nuke.createNode( 'Read', params , inpanel =  inpanel  )

	return n
	



def create_future_reader( wnode , frange = None ):

	'create future reader'

	path    = nk.node.filename( wnode )

	pattern = f'{path} {frange or wnode.frameRange()}'

	reader = __mod__.create_image_reader( pattern , inpanel = False  )

	nk.node.copy_location( wnode , reader , 30 , 30  )

	return reader




def read_from_write( wnode , frange = None  ):

	nk.node.reload( wnode )

	path = nk.node.filename( wnode , proxy_mode = False ) or nk.node.filename( wnode , proxy_mode = True )

	if not path:
		raise IOError( f'No such path in node {wnode.fullName()}' )

	path = nk.localize.get_source_path( path )

	# raise Exception( 'Corregir aqui que el path no sea el del localize si no el remoto' ) 

	path = path.last_version()


	if not path.parent().isdir():
		raise IOError( f'No such render {path.parent().basename()}/{path.basename()}' )

	pattern = f'{path} {frange or wnode.frameRange()}'

	reader = __mod__.create_image_reader( pattern , inpanel = False  )

	nk.node.copy_location( wnode , reader , 30 , 30  )

	return reader




########  ######## ##       #### ##    ## ##    ## 
##     ## ##       ##        ##  ###   ## ##   ##  
##     ## ##       ##        ##  ####  ## ##  ##   
########  ######   ##        ##  ## ## ## #####    
##   ##   ##       ##        ##  ##  #### ##  ##   
##    ##  ##       ##        ##  ##   ### ##   ##  
##     ## ######## ######## #### ##    ## ##    ## 




'old relink'
def relink____( rnode ):



	if rnode.locked():

		'Nodos en live groups'

		return 



	if rnode.hasError():

		for knob, knob_path in nk.node.file_knobs( rnode ):

			if not knob_path:
				continue 

			if knob_path.parent().isdir():
				continue

			# if knob_path.endswith('.mxf'): continue

			

			'testing localize path'
			test_path = nk.localize.get_localize_path( knob_path )
			
			if test_path.parent().isdir():
				knob.setValue( test_path )
				return

			'testing source path'
			test_path = nk.localize.get_source_path( knob_path )

			if test_path.parent().isdir():
				knob.setValue( test_path )
				return

			'testing relative to script path'
			script_path = nk.script.script_path()


			if script_path:

				for script_level in script_path.parent().levels():

					for level in knob_path.parent().levels()[1:]:

						# print( path.parent() , level )

						tail = knob_path.parent().replace( level , '' , 1 )

						if tail.startswith('/'): tail = tail[1:]

						test_path = script_level( tail )( knob_path.basename() )

						if test_path.parent().isdir():
							knob.setValue( test_path )
							return						




def relink( rnode , alt_path = None ):


	if rnode.locked():
		'Nodos en live groups'
		return 

	for knob, knob_path in nk.node.file_knobs( rnode ):

		if not knob_path:
			continue 

		# 'el path actual existe, no lo cambiamos'
		# if knob_path.parent().isdir():
		# 	continue

		
		src_path = nk.localize.get_source_path( knob_path )

		loc_path = nk.localize.get_localize_path( src_path )

		if loc_path.parent().isdir():

			last_frame = rnode.lastFrame() 

			norm_path = loc_path.normalize_padding()

			last_file = ( norm_path % last_frame ) if '%' in norm_path else loc_path

			loc_online = mdl.shell( last_file ).isfile()

			if loc_online:

				knob.setValue( loc_path )

				log.debug( f'relink to loc {rnode.fullName()} -> {loc_path}' )

				return


		knob.setValue( src_path )

		log.debug( f'relink to src {rnode.fullName()} -> {src_path}' )

		'Buscar si existe en local'		























##        #######     ###    ########  
##       ##     ##   ## ##   ##     ## 
##       ##     ##  ##   ##  ##     ## 
##       ##     ## ##     ## ##     ## 
##       ##     ## ######### ##     ## 
##       ##     ## ##     ## ##     ## 
########  #######  ##     ## ########  





def load( multiple = False ):

	n = nuke.selectedNode() if nuke.selectedNodes() else None

	default = nk.node.filename( n ) if n else None 

	if default:

		default = nk.localize.get_source_path( default )

	'seleccion en disco'

	sel = nuke.getClipname( 'Loader' , pattern='*.*' , default = default ,  multiple = True ) or []

	sel = [ mdl.shell(p) for p in sel ]

	folders = [ p for p in sel if p.isdir() ]

	clipnames = [ p for p in sel if p not in folders ]


	'Scan folders'

	done = 0

	total = len( folders )

	while folders:

		with nk.taskbar.delegated_taskbar( 'Folder Scan' ) as taskbar:

			if taskbar.isCancelled():
				return	

			cur = mdl.shell( folders.pop(0) )

			taskbar.send( cur , done  , total )

			filename_list = nuke.getFileNameList( cur )

			for fn in filename_list:

				if taskbar.isCancelled():
					return	

				path = cur( fn )

				if path.isdir():

					folders.append( path )

					total += 1

				else:

					ext = mdl.shell( nuke.stripFrameRange( path ) ).ext().lower()

					if ext in ALL_EXTS:

						clipnames.append( path )


			done += 1


	readers = []

	inpanel = len( clipnames ) == 1

	nodes = []

	if not clipnames: return

	
	# nk.utils.click_info()


	prev_level = len( clipnames[0].split('/') )


	'load clipnames'

	for pattern in clipnames:

		path = mdl.shell( nuke.stripFrameRange( pattern ) )

		ext = path.ext().lower()

		if ext in IMG_EXTS + MOV_EXTS:

			n = __mod__.create_image_reader( pattern , inpanel )
			nodes.append( n )


		elif ext in SCENE_EXTS:

			def create_scenegrapth():
				nuke.createScenefileBrowser( pattern , "" )

			nuke.executeInMainThreadWithResult( create_scenegrapth )	


		elif ext in GEO_EXTS:
			
			params = 'file {%s}' % pattern

			n = nuke.createNode( 'ReadGeo2', params ,  inpanel =  inpanel  )

			nodes.append( n )


		elif ext in DEEP_EXTS:
			
			params = 'file {%s}' % pattern

			n = nuke.createNode( 'DeepRead', params , inpanel =  inpanel  )

			nodes.append( n )

		elif ext in AUDIO_EXTS:
			
			params = 'file {%s}' % pattern

			n = nuke.createNode( 'AudioRead', params , inpanel =  inpanel  )

			nodes.append( n )

		elif ext in NK_EXTS:

			'loader into group'

			n = nk.script.import_nodes( pattern )


			# n = nuke.createNode( 'Group', inpanel =  inpanel  )

			# n['label'].setValue( path.basename() )

			# with n:
			# 	nuke.nodePaste( pattern )

			nodes.append( n )


	[ n.setSelected( True ) for n in nodes ]






			



SCENE_EXTS = '.usd', '.usda', '.usdz', '.usdc', '.abc'

IMG_EXTS   = '.cin','.dpx','.exr','.hdr','.jpg','.jpeg','.null','.psd', '.pic','.png','.sgi','.tga','.tif','.tiff','.xpm','.yuv'

MOV_EXTS   = '.mov' ,'.mp4','.mxf','.avi'

GEO_EXTS   = '.obj','.fbx'

DEEP_EXTS  = '.dtex', '.dshd', '.deepshad'

AUDIO_EXTS = '.wav', '.wave', '.aif', '.aiff'

NK_EXTS    = '.nk' , '.autosave' , '.render' 

ALL_EXTS = SCENE_EXTS + IMG_EXTS + MOV_EXTS + NK_EXTS + GEO_EXTS + DEEP_EXTS + AUDIO_EXTS
















