


import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts

import mdl
import nk
import fbp

from contextlib import contextmanager


__mod__ = mdl.uberModule()



 ######   #######  ##        #######  ########  #### ######## ######## 
##    ## ##     ## ##       ##     ## ##     ##  ##       ##  ##       
##       ##     ## ##       ##     ## ##     ##  ##      ##   ##       
##       ##     ## ##       ##     ## ########   ##     ##    ######   
##       ##     ## ##       ##     ## ##   ##    ##    ##     ##       
##    ## ##     ## ##       ##     ## ##    ##   ##   ##      ##       
 ######   #######  ########  #######  ##     ## #### ######## ######## 


def colorize_reader( rnode ):

	path = nk.node.filename( rnode )

	script_path = nk.script.script_path()

	shot_path = fbp.project.shot_path()

	if not path or not script_path:

		color = 0

	elif path.isunder( fbp.LOCAL ):

		color = 2583735807 # purple

	elif path.isunder( fbp.NAS2D ):

		if path.isunder( shot_path( 'render' )( script_path.name() ) ):

			color = 0x364704ff

		else:

			color = 0x24241ff  # green/blue 

	elif path.isunder( fbp.NAS3D ):

		color = 52913919  # blue 

	else:

		color = 3036741631 # dark grey

	rnode['tile_color'].setValue( color )

	# log.info( 'Colorized node' )










##        #######     ###    ########  
##       ##     ##   ## ##   ##     ## 
##       ##     ##  ##   ##  ##     ## 
##       ##     ## ##     ## ##     ## 
##       ##     ## ######### ##     ## 
##       ##     ## ##     ## ##     ## 
########  #######  ##     ## ########  



	


def load( multiple = False ):

	n = nuke.selectedNode() if nuke.selectedNodes() else None

	default = nuke.filename( n ) if n else None

	'seleccion en disco'

	sel = nuke.getClipname( 'Loader' , pattern='*.*' , default = default ,  multiple = True ) or []

	sel = [ mdl.shell(p) for p in sel ]

	folders = [ p for p in sel if p.isdir() ]

	clipnames = [ p for p in sel if p not in folders ]

	'Scan folders'

	done = 0

	total = len( folders )

	print( '\n'*20 )

	while folders:

		with nk.task.delegated_taskbar( 'Folder Scan' ) as taskbar:

			cur = mdl.shell( folders.pop(0) )

			for P,D,F,S in cur.scan_seqs():

				if taskbar.isCancelled():
					return	

				D = [ d for d in D if d != 'history' or not d.startswith('.') ]

				F = [ P(f) for f in F if P(f).ext() in ASSET_EXTS ]

				S = [ f"{P(s[0]).replace( '#' , '#'*len(s[2]) )} {int(s[1])}-{int(s[2])}" for s in S if P(s[0]).ext() in ASSET_EXTS ]

				log.info( f'\n\n{P}\n\nD:{D}\nF:{F}\nS:{S}\n' )

				if S and P.isunder( fbp.NAS3D ) and '/OUT/' in P:

					S = [ S[0] ] 



				done += 1

				total += len( D)

				taskbar.send( P , done  , total )

				for path in F+S:

					clipnames.append( path )


	readers = []

	inpanel = len( clipnames ) == 1

	nodes = []

	if not clipnames: return

	prev_level = len( clipnames[0].split('/') )

	'load clipnames'

	for pattern in clipnames:

		path = mdl.shell( nuke.stripFrameRange( pattern ) )

		ext = path.ext().lower()


		log.info( f'{pattern} {path} {ext}' )


		if ext in IMG_EXTS + MOV_EXTS:

			n = nuke.createNode( 'Read', 'file {%s}' % pattern  , inpanel =  inpanel  )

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

ASSET_EXTS = SCENE_EXTS + IMG_EXTS + MOV_EXTS + GEO_EXTS + DEEP_EXTS + AUDIO_EXTS






