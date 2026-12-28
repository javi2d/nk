

import logging
log = logging.getLogger(__name__)

import sys
import time
import os
import itertools

import nuke

import mdl
import nk



from contextlib import contextmanager


ACTIVE_PROJECT = nk.SANDBOX       #( 'default_project' ).mkdir()

nk.PROJECT_SHOT_PREFIX = 'sh_'


__mod__ = mdl.uberModule()


 ######  ########    ###    ########  ######## ##     ## ########  
##    ##    ##      ## ##   ##     ##    ##    ##     ## ##     ## 
##          ##     ##   ##  ##     ##    ##    ##     ## ##     ## 
 ######     ##    ##     ## ########     ##    ##     ## ########  
      ##    ##    ######### ##   ##      ##    ##     ## ##        
##    ##    ##    ##     ## ##    ##     ##    ##     ## ##        
 ######     ##    ##     ## ##     ##    ##     #######  ##        


# if nuke.GUI:
	
# 	if not nuke.toolbar('Nuke').findItem('Project'):

# 		MENU = nuke.toolbar('Nuke').addMenu( 'Project' )

# 		MENU.setVisible(False)


MENU = None



def activate():


	nk.callback.add_callback( __mod__.root_onCreate , 'onCreate' , 'Root' )


def root_onCreate():

	__mod__.build_menu()





########  ##     ## #### ##       ########     ##     ## ######## ##    ## ##     ## 
##     ## ##     ##  ##  ##       ##     ##    ###   ### ##       ###   ## ##     ## 
##     ## ##     ##  ##  ##       ##     ##    #### #### ##       ####  ## ##     ## 
########  ##     ##  ##  ##       ##     ##    ## ### ## ######   ## ## ## ##     ## 
##     ## ##     ##  ##  ##       ##     ##    ##     ## ##       ##  #### ##     ## 
##     ## ##     ##  ##  ##       ##     ##    ##     ## ##       ##   ### ##     ## 
########   #######  #### ######## ########     ##     ## ######## ##    ##  #######  



'menu'

def build_menu():


	'Si hay un script abierto hay que mantener el proyecto del script (comparandolo con los recent)'

	'Mirar los matching folders y quedarse solo con el ultimo'
	MENU = nk.cmd.add_menu( 'Nuke/Project' , index = 0 )

	MENU.clearMenu()
	
	MENU.addCommand( '.' , lambda : __mod__.build_menu() )

	MENU.addSeparator()

	recent_projects = __mod__.get_recent_projects()

	last_project = recent_projects[-1]

	project_label = last_project.replace( '/' , '\\' )

	project_label = last_project.name()

	PRJ_MENU = MENU.addMenu( f'{project_label.upper()}' )

	PRJ_MENU.addCommand( '..' , lambda : __mod__.select_project_root()  )

	PRJ_MENU.addSeparator()


	for recent in reversed( recent_projects ):

		recent_label = recent.replace( '/' , r'\/' )

		def command( path = recent ):
			return lambda : __mod__.add_recent_project( path )

		PRJ_MENU.addCommand( f'{recent_label}' , command()  )	


	MENU.addSeparator()

	EMPTY = []

	for folder,scripts in __mod__.scan_scripts( last_project ):

		relpath = folder.relpath( last_project ) or '..'

		for script in reversed( scripts ):

			def command( path = folder(script) ):
				return lambda : __mod__.cmd_load_script( path )

			MENU.addCommand( f'{relpath}/{script}' , command()   )

		def command( path = folder):
			return lambda : __mod__.cmd_new_script( path )		

		MENU.addCommand( f'{relpath}/+' , command() )

	nuke.addFavoriteDir( 'PROJECT' ,  last_project )

	log.info( f' << Build Menu' )




 ######   #######  ##     ## ##     ##    ###    ##    ## ########   ######  
##    ## ##     ## ###   ### ###   ###   ## ##   ###   ## ##     ## ##    ## 
##       ##     ## #### #### #### ####  ##   ##  ####  ## ##     ## ##       
##       ##     ## ## ### ## ## ### ## ##     ## ## ## ## ##     ##  ######  
##       ##     ## ##     ## ##     ## ######### ##  #### ##     ##       ## 
##    ## ##     ## ##     ## ##     ## ##     ## ##   ### ##     ## ##    ## 
 ######   #######  ##     ## ##     ## ##     ## ##    ## ########   ######  




def get_recent_projects():

	with nk.USER_DATA.write() as data:

		projects = data.setdefault( 'projects' , [] )

		projects[:] = projects or [ __mod__.ACTIVE_PROJECT ]

		projects[:] = [ mdl.shell(p) for p in projects if mdl.shell(p).isdir() ]	

	return projects


def add_recent_project( path ):

	path = mdl.shell( path , delegated = True )

	cur_projects = __mod__.get_recent_projects()

	with nk.USER_DATA.write() as data:

		projects = data['projects']

		projects[:] = [ mdl.shell(p) for p in projects if mdl.shell(p).isdir() ]	

		if path in projects:

			projects.remove( path ) 

		projects.append( path )
	
	__mod__.build_menu()



def select_project_root():

	project_folder = nuke.getFilename( 'Select Project Folder' ,  pattern = '*/'  ) 

	if not project_folder: return

	project_folder = mdl.shell( project_folder )

	'configure project'

	__mod__.add_recent_project( project_folder )

	if nk.script.script_path():

		res = nuke.ask( 'Changing to project %s, open a new Nuke?' % project_folder )

		if res:

			nuke.scriptNew()

		else:
			nk.script.script_close()

			__mod__.ACTIVE_PROJECT = project_folder

	__mod__.build_menu()


def cmd_load_script( script_path ):

	print( script_path )
	return

	script_path = mdl.shell( script_path )
	nuke.scriptOpen( script_path )



def cmd_new_script( shot_folder ):

	'Create new script under shot folder using the NK_USER var'
	
	shot_folder = mdl.shell( shot_folder )

	default = shot_folder( f'{shot_folder.basename()}_comp' )

	res = nuke.getFilename( 'New Script' ,  pattern = '*.nk' , default = default )

	if not res: return

	script_path = mdl.shell( res )

	if not script_path.endswith('.nk'):
		script_path += '.nk'

	script_path.mkfile()

	nuke.scriptOpen( script_path )

	__mod__.build_menu()




def cmd_new_shot():

	project_folder = __mod__.ACTIVE_PROJECT

	'TODO make choice of shots or manually enter text'

	res = nuke.getFilename( 'New Shot' ,  pattern = '*/' , default = project_folder+'/')

	if res:

		trg = mdl.shell( res )

		SHOT_PREFIX = 'sh_' 

		if not trg.basename().startswith( SHOT_PREFIX ):

			trg = trg.parent()( SHOT_PREFIX + trg.basename() )  

		trg.mkdir()

		__mod__.build_menu()



def scan_scripts( root ):

	'Scan project folder for .nk'

	'Scan shots'

	shots = []

	for P,D,F in root.scan():

		D[:] = [ d for d in D if not d.startswith( '.' ) ]

		scripts = [ P(f) for f in F if f.endswith('.nk') ]

		if not scripts and not P.basename().startswith( nk.PROJECT_SHOT_PREFIX ):

			continue

		scripts = [ p.basename() for p in sorted( scripts , key = lambda i: i.mtime() ) ] 

		yield P , scripts 


