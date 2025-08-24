


import logging
log = logging.getLogger(__name__)

import os

import nuke
import nk
import mdl
import time

import fnmatch

import tarfile

import pprint


from contextlib import contextmanager
from datetime import datetime


__mod__ = mdl.uber.uberModule()



   ###    ########   ######  ##     ## #### ##     ## ######## 
  ## ##   ##     ## ##    ## ##     ##  ##  ##     ## ##       
 ##   ##  ##     ## ##       ##     ##  ##  ##     ## ##       
##     ## ########  ##       #########  ##  ##     ## ######   
######### ##   ##   ##       ##     ##  ##   ##   ##  ##       
##     ## ##    ##  ##    ## ##     ##  ##    ## ##   ##       
##     ## ##     ##  ######  ##     ## ####    ###    ######## 




def archive_render_script( wnode ):
	
	nuke.scriptSave()

	script_path = nk.script.script_path()

	if not script_path.isfile():
		return	

	node_path = nk.node.filename( wnode )

	tagname = node_path.tagname()

	'Temporal script path to grab corrent timestamp'

	ext = 'nk.render'

	tmp = script_path.parent()( f'{tagname}.{ext}' )

	nk.script.export_dependent_nodes( wnode , tmp )

	'Also naming olny in archive'

	tail = f'{tmp.datestamp()}/{tmp.timestamp()}.{tagname}.{ext}'

	trg = __mod__.archive_script( tmp )

	log.info( f'\n\n@ nk.create_render_snapshot: { trg }\n' )

	return trg





def archive_script( script_path ):

	'Aqui entran .nk .nk.autosave y .nk.render'

	script_path = mdl.shell( script_path , delegated = 1 )

	if not script_path.isfile() or script_path.basename() == '.autosave':
		return	

	history_folder = script_path.parent()( nk.HISTORY_TAG ).mkdir( touch = True )

	tail = f'{script_path.datestamp()}/{script_path.timestamp()}.{script_path.basename()}'

	trg = history_folder( tail )

	if trg.isfile():
		return

	trg.parent().mkdir( touch = True )

	if any( script_path.endswith( i ) for i in ('.nk.autosave' , '.nk.render') ):
		
		script_path.mv( trg )

		log.info( f'\n\n@ nk.history.archive_script (mv) -> ./{tail}\n'  )

	elif script_path.endswith('.nk') :

		script_path.cp( trg )

		log.info( f'\n\n@ nk.history.archive_script (cp) -> ./{tail}\n'  )

	else:

		raise Exception( f'Error in history.archive_script with file {script_path}' )

	return trg		







def search_taskbar( root , tagname ):

	matches = []

	with nk.taskbar.delegated_taskbar( 'Search' ) as taskbar:

		counter = 0

		for P,D,F in root.walk():

			counter += 1 
			taskbar.send( P , counter%100  , 100 )	
			if taskbar.isCancelled(): return

			matches += [ P(f) for f in F if f'.{tagname}.' in f  ]	

	return matches





########     ###    ######## ##     ##  ######  
##     ##   ## ##      ##    ##     ## ##    ## 
##     ##  ##   ##     ##    ##     ## ##       
########  ##     ##    ##    #########  ######  
##        #########    ##    ##     ##       ## 
##        ##     ##    ##    ##     ## ##    ## 
##        ##     ##    ##    ##     ##  ######  



def scan_history_folder( node ):

	'load render snapshot looking up in the render folder'

	matches = []

	node_path = nk.node.filename( node )

	if node_path:

		node_path = nk.localize.get_source_path( node_path )

		'locate render history folder'

		history_folder = None

		for level in node_path.parent().levels():

			sample = level( nk.HISTORY_TAG )

			if sample.isdir():

				history_folder = sample
				break

		if history_folder:

			'found tagname'

			tagname = node_path.tagname()

			for P,D,F in history_folder.scan( f'*.{tagname}.nk*' ):

				matches += [ P(f) for f in F ]

	
	return matches



##        #######     ###    ########  
##       ##     ##   ## ##   ##     ## 
##       ##     ##  ##   ##  ##     ## 
##       ##     ## ##     ## ##     ## 
##       ##     ## ######### ##     ## 
##       ##     ## ##     ## ##     ## 
########  #######  ##     ## ########  




def load_snapshot( node = None ):

	if node:

		node_path = nk.node.filename( node )

		matches = __mod__.scan_history_folder( node )

		if matches:

			tagname = node_path.tagname()

			if len( matches ) > 1:

				matches = sorted( matches , key = lambda i: -i.mtime() )

				items = [ f'{p.datestamp()} > {p.timestamp()}' for p in matches ]

				idx = nuke.choice( 'history' , tagname , items )

				if idx == None:
					return

				script = matches[idx]

			else:

				script = matches[0]


			group =  nk.script.import_nodes( script )		

			log.info( f'@ nk.history.load_snapshot (render): { script }' )

			nk.node.copy_location( node , group , 30 )

			return group

		else:
			
			nuke.message( f'No history matches for {node_path.basename()}' )
			return


	else:

		'No seleceted nodes , prompt to load script snapshot'

		script_path = nk.script.script_path()
		
		if not script_path:
			raise IOError( f'Load Snapshot: Script not saved')

		tagname = script_path.tagname()

		history_folder = script_path.parent()( nk.HISTORY_TAG )

		script = nuke.getFilename( 'Select Snapshot' ,  pattern = f'*.{tagname}.nk*' , default = history_folder + '/' )

		if script:

			group = nk.script.import_nodes( script )

			log.info( f'@ nk.history.load_snapshot (script): { script }' )

			return group







########  ######## ########  ##     ## #### ##       ########  
##     ## ##       ##     ## ##     ##  ##  ##       ##     ## 
##     ## ##       ##     ## ##     ##  ##  ##       ##     ## 
########  ######   ########  ##     ##  ##  ##       ##     ## 
##   ##   ##       ##     ## ##     ##  ##  ##       ##     ## 
##    ##  ##       ##     ## ##     ##  ##  ##       ##     ## 
##     ## ######## ########   #######  #### ######## ########  










def rebuild_scan_history( root ):

	root = mdl.shell( root )

	ref_tagnames = set()

	scripts = {}

	with mdl.clock.timeit():

		with nk.taskbar.delegated_taskbar( 'History Scan' ) as taskbar:

			for P,D,F in root.scan():

				for fsh in [ P(f) for f in F ]:	

					taskbar.send( f'{P}' )
					if taskbar.isCancelled(): return	

					chunks = fsh.basename().split('.')

					ext = None

					if 'nk' in chunks:

						tagname = chunks[ chunks.index('nk') - 1 ]				

						if any( [ fsh.endswith( e ) for e in ( '.nk.save','.nk.autosave','.nk.render' ) ] ):

							'already categorized files'

							ext = '.'.join( chunks[-2:] )

							if ext in ( 'nk.save','nk.autosave' ):

								ref_tagnames.add( tagname )

						elif tagname in ref_tagnames:

							'is script save or autosave'

							ext = 'nk.autosave' if 'autosave' in chunks else 'nk.save'

						else:

							log.info( f' reading {fsh}' )
							src_path = nk.script.read_script_name( fsh )

							if src_path:

								if tagname == src_path.tagname():

									ext = 'nk.save'
									ref_tagnames.add( tagname )

								else:
								
									ext = 'nk.render'
					

						if ext:

							bname = f'{fsh.timestamp()}.{tagname}.{ext}'


							scripts.setdefault( bname , [] ).append( fsh )
							continue

	return scripts
	

	# log.info( f'Found {len(scripts)} tagnames' )
	# log.info( f'Found {len(other)} other files')

	# dupes = [ (k,len(v)) for k,v in scripts.items() if len(v)>1 ]

	# log.info(f'Found dupes {dupes}')


def rebuild_normalize_history( history ):

	'Move scripts to /history_norm'

	history_norm = history.parent()( 'history_norm' )

	scripts = __mod__.rebuild_scan_history( history )

	with nk.taskbar.delegated_taskbar( 'History Norm' ) as taskbar:

		for bname , items  in scripts.items():

			taskbar.send( f'{bname}' )
			if taskbar.isCancelled(): return	

			src = sorted( items , key = lambda f: f.size() )[0]

			trg = history_norm( f'{src.datestamp()}/{bname}' )

			src.mv( trg )
			
			log.info( f'{bname}: {trg}')


	root = history.parent()

	history.mkdir( touch = True )
	history.mv( root( f'history.{history.timestamp()}' ) )

	history_norm.mv( root( nk.HISTORY_TAG ) )

	for hf in root('*history*').glob():

		for P,D,F in hf.walk():

			if not P.listdir():

				log.info(f'Deleting Empty Folder {P}')
				os.rmdir( P ) 


	
	







