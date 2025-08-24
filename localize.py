



import logging
log = logging.getLogger(__name__)

import sys
import time
import os
import threading

import platform

import nuke
import mdl
import nk


LAPSE = time.time()

LOCALIZE_TAG = '@localize'


__mod__ = mdl.uber.uberModule()



########  ########   #######   ######   ######  
##     ## ##     ## ##     ## ##    ## ##    ## 
##     ## ##     ## ##     ## ##       ##       
########  ########  ##     ## ##        ######  
##        ##   ##   ##     ## ##             ## 
##        ##    ##  ##     ## ##    ## ##    ## 
##        ##     ##  #######   ######   ######  


def localize_folder():

	'directorio local de locaclizacion'

	return nk.TEMP( nk.LOCALIZE_TAG )







def flat_path( path ):

	path = mdl.shell( path )

	flat = path.replace( ':', '' , 1 )
	while flat.startswith('/'):
		flat = flat.replace('/','',1)

	return flat


def unflat_path( flat_path ):

	flat_path = flat_path[1:] if flat_path.startswith('/') else flat_path

	root , tail = flat_path.split( '/' , 1 )

	if platform.system() == 'Windows':

		if len(root)==1:
			path = '%s:/%s' % ( root,tail ) 

		else:
			path = '//%s/%s' % ( root,tail ) 

	else:
		path = '/%s/%s' % ( root,tail )	

	return mdl.shell( path )


def split_path( path ):

	path = mdl.shell( path )
	
	chunks = path.rsplit(  f'/{nk.LOCALIZE_TAG}/' , 1 )		

	return chunks



 ######  ########   ######  
##    ## ##     ## ##    ## 
##       ##     ## ##       
 ######  ########  ##       
      ## ##   ##   ##       
##    ## ##    ##  ##    ## 
 ######  ##     ##  ######  



def get_source_path( path ):

	chunks = __mod__.split_path( path )

	if len( chunks ) == 2:
		'its a localized path'
		return __mod__.unflat_path( chunks[-1] )
	else:
		'its a non localized path'
		return path




def switch_to_source( node , update ):

	'Lo haremos con filename, solo el activo'

	'Si el src no existe poner un temp label y no cambiar'

	'Debe existir el directorio'

	frame_range = node.frameRange()

	for knob,value in nk.node.file_knobs( node ):

		if not value: continue

		src_path = __mod__.get_source_path( value ) 	

		if src_path.parent().exists():

			knob.setValue( src_path )

		else:

			nk.label.set_temporal_label( node , nk.label( 'No Source Found' , color = 'red' , size = 100  ) )










##        #######   ######  
##       ##     ## ##    ## 
##       ##     ## ##       
##       ##     ## ##       
##       ##     ## ##       
##       ##     ## ##    ## 
########  #######   ######  



def get_localize_path( path ):

	'get the localized form of path'

	chunks = mdl.shell( path ).rsplit(  f'/{nk.LOCALIZE_TAG}/' , 1 )	

	localize_folder = __mod__.localize_folder()


	if len( chunks ) == 2:
		'its a localized path pero puede ser un falso localize'

		loc_path = localize_folder( chunks[-1] )

		return loc_path		

	else:
		'its a non localized path'

		flat_path = __mod__.flat_path( chunks[-1] )

		loc_path = localize_folder( flat_path )

		return loc_path




def switch_to_localized( node , force_update ):

	# with mdl.clock.timeit():

	frame_range = node.frameRange()
	
	for knob,value in nk.node.file_knobs( node ):

		if not value:
			continue

		src_path = __mod__.get_source_path( value )

		if src_path.isunder( nk.LOCAL ):
			continue

		loc_path = __mod__.get_localize_path( value )
		
		if force_update:

			'localize task'

			# norm_path = loc_path.normalize_padding()

			# frames = [ norm_path % f for f in frame_range ] if '%' in norm_path else [ loc_path ]


			frames = loc_path.seq_frames( frame_range )


			todo = [ ( __mod__.get_source_path( src ) , __mod__.get_localize_path( src ) ) for src in frames ]

			def post_update( node = node , knob = knob , loc_path = loc_path ):

				'En sync se lanza con executeInMainThread'

				knob.setValue( loc_path )
				node['reload'].execute()

			# mdl.debug()


			task = nk.sync( 'Localize' , todo , post = post_update ).start( 3 )					

		else:

			knob.setValue( loc_path )









   ###    ##    ## ##    ## 
  ## ##   ###   ##  ##  ##  
 ##   ##  ####  ##   ####   
##     ## ## ## ##    ##    
######### ##  ####    ##    
##     ## ##   ###    ##    
##     ## ##    ##    ##   


	
def switch_to_any( node ):


	'Hay 3 locations posibles para el material LOCAL/@localize REMOTE/@localize o SRC'

	if node.locked():
		return 

	script = []

	for knob,value in nk.node.file_knobs( node ):

		if not value: continue 

		if value.endswith('.mxf'): continue


		found = value

		loc_path = __mod__.get_localize_path( value )
		src_path = __mod__.get_source_path( value )

		for path in ( loc_path , src_path ):
			
			if path.parent().isdir():
				
				found = path
				break			

		knob.setValue( found )



'hacerlo con readKnobs, probarlo en onCreate' 'file "path" proxy "path" '

'Changing file knob containing a reference to an mxf file in onCreate read'







