




import logging
log = logging.getLogger(__name__)


import mdl


import sys
import os
import time
import random
import glob
import re
import types
import ast
import platform
import pickle

import hashlib

import difflib

import shutil
import importlib
from datetime import datetime

import inspect
from contextlib import contextmanager

import pprint



os.environ["HOME"] = os.path.expanduser('~')



def __call__( self , route , **kwargs ):

	kwargs['delegated'] = kwargs.setdefault( 'delegated' , 0 ) + 1
	return __mod__.Shell( route , **kwargs )


__mod__ = mdl.uberModule()



 ######  ##     ## ######## ##       ##       
##    ## ##     ## ##       ##       ##       
##       ##     ## ##       ##       ##       
 ######  ######### ######   ##       ##       
	  ## ##     ## ##       ##       ##       
##    ## ##     ## ##       ##       ##       
 ######  ##     ## ######## ######## ######## 


class Shell( str ):



	 ######  ########    ###    ######## ####  ######  
	##    ##    ##      ## ##      ##     ##  ##    ## 
	##          ##     ##   ##     ##     ##  ##       
	 ######     ##    ##     ##    ##     ##  ##       
		  ##    ##    #########    ##     ##  ##       
	##    ##    ##    ##     ##    ##     ##  ##    ## 
	 ######     ##    ##     ##    ##    ####  ######  



	@staticmethod
	def normalize( route  ):

		assert isinstance( route , str )
		
		route = str( route )
		route = os.path.normpath( route )

		'Normalize the path with / separator'
		route = os.path.expandvars( os.path.expanduser( route ) )
		route = route.replace( '\\' , '/' )#.rstrip(  '/' )

		route = route.rstrip( '/' )

		route = route + '/' if route.endswith(':') else route

		return route

	@staticmethod
	def join( head , tail , delegated = 0 ):

		assert isinstance( tail , str )

		tail = __mod__.Shell.normalize( tail )

		'is absolute?'
		if os.path.isabs( tail ):
			return tail

		if head == None:

			frame = sys._getframe( 1 + delegated )
			caller_path = inspect.getframeinfo( frame ).filename
			caller_path = os.path.abspath( caller_path )
			caller_path = __mod__.Shell.normalize( caller_path )

		# if '.zip/' not in caller_path:

			assert os.path.isfile( caller_path ) , f'Invalid caller path {caller_path} {frame}'

			head = os.path.dirname( caller_path )
			
			

		elif head == '':

			head = os.path.abspath('')

		else:

			head = __mod__.Shell.normalize( head )

		head = head + '/' if head.endswith(':') else head	

		route = os.path.join( head,tail)
		route = os.path.abspath( route )
		route = __mod__.Shell.normalize( route )

		return route




	##    ## ######## ##      ##                 
	###   ## ##       ##  ##  ##                 
	####  ## ##       ##  ##  ##                 
	## ## ## ######   ##  ##  ##                 
	##  #### ##       ##  ##  ##                 
	##   ### ##       ##  ##  ##                 
	##    ## ########  ###  ###  



	def __call__( self , route ):

		if not isinstance( route , str ):

			raise TypeError( '"route" should be str, current is : <%s> "%s"' % ( type(route).__name__ , repr(route) ) )

		path = __mod__.Shell.join( self , route )

		return __mod__.Shell( path )


	def __new__( cls , route  , delegated = 0  ):

		if isinstance( delegated , bool ):

			delegated = int( delegated )


		if not isinstance( route , str ):

			raise TypeError( '"route" should be str, current is : <%s> "%s"' % ( type(route).__name__ , repr(route) ) )

		if not isinstance( delegated , int ):

			raise TypeError( '"delegated" should be bool or int, current is : <%s> "%s"' % ( type(delegated).__name__ , repr(delegated) ) )		

		
		path = __mod__.Shell.join( None ,  route , delegated = delegated + 1 )

		self = str.__new__( cls , path )
		
		self.__lock__ = 0

		return self


	def __add__( self , other ):


		if other == '/':

			return str(self) + other

		return __mod__.Shell( str(self) + other )


	def __mod__( self , other ):

		return __mod__.Shell( str(self) % other )


	def __eq__( self , other ):

		# other = __mod__.Shell( other  )

		if isinstance( other , str ):

			other = str( other )

		return str( self ) == other


	def __hash__(self):
		return hash( str(self) )


	def __or__( self , other ):

		return self if self.exists() else other



	########     ###    ######## ##     ## 
	##     ##   ## ##      ##    ##     ## 
	##     ##  ##   ##     ##    ##     ## 
	########  ##     ##    ##    ######### 
	##        #########    ##    ##     ## 
	##        ##     ##    ##    ##     ## 
	##        ##     ##    ##    ##     ## 

	'Operaciones con argumentos, wrappers de os.path, shutils etc cuya operacion implique al fichero seleccionado'

	def winpath( self ):

		return self.replace('/' , '\\' )

	def format(self,*args,**kwargs):

		res = str.format( self , *args , **kwargs  )
		return __mod__.Shell( res )

	def replace_root( self , old , new ):

		return __mod__.Shell( self.replace(old,new,1) )





	def relpath( self , root ):

		'esto devuelve una string'
		root = __mod__.Shell.normalize( root )

		if self == root:

			return ''

		else:

			root = root if root.endswith('/') else root + '/'

			if self.startswith( root ):
				return self.replace( root  , '' )

			else:
				
				raise RuntimeError( f'Path "{self}" is not relpath of "{root}"' )

	def isunder( self , root ):

		root = __mod__.Shell.normalize( root )
		root = root if root.endswith('/') else root + '/'
		return self.startswith( root )


	def tail( self , idx ):

		chunks = self.split('/')

		idx = min( len(chunks) , idx )

		return '/'.join( chunks[-idx:] )



	def slice( self , idx  , reverse = False ):

		chunks = self.split('/')

		if idx == 0:

			return chunks[::-1] if reverse else chunks

		elif idx > 0:

			if reverse:
				chunks =  chunks[::-1][idx:][::-1]
			else:
				chunks = chunks[:idx]

			return  __mod__.Shell( '/'.join( chunks ) )

		else:

			if reverse:
				chunks = chunks[::-1][:idx][::-1] 
			else:
				chunks = chunks[idx:] 

			return '/'.join( chunks )



	def levels( self ):
		
		'Devuelve una lista de los niveles del path'

		result = []

		_prev = self

		while 1:
			result.append( _prev )
			_next = _prev.parent()
			if _next == _prev:
				break
			_prev = _next

		return result


	def unit( self ):

		'Devuelve la ruta a la unidad del path'

		return self.levels()[-1]


	def mount( self ):

		'Asegura que la unidad en windows se monta'

		unit = self.unit()

		if unit.exists():
			return self

		'hacerlo relativo al OS'

		# if unit.endswith( ':/' ):
		# 	unit = unit.replace( '/', '' )

		unit = unit.replace( '/' , '\\' )

		try:
			p = subprocess.check_call( 'start %s' % unit , shell=True , timeout = 2 )
			p.join()

		except:
			log.warn(('ERROR: Unable to mount %r' % self ))
			return None

		return self


	def basename( self ):
		return os.path.basename( str(self) )


	def baseroot( self ):
		return self.dirname()( self.name() )

	def name( self ): 
		return os.path.splitext( self.basename() )[0]	

	def ext( self ): 
		return os.path.splitext( self.basename() )[1]






	def tagroot( self ):

		return self.dirname()( self.basename().split('.')[0] )

	def tagname( self ):

		return self.tagroot().basename()

	def tagext( self ):

		return '.' + '.'.join( self.basename().split('.')[1:] )




	def dirname( self ): 
		return type(self)( os.path.dirname( str(self) ) )
		
	parent = dirname

	def isfile( self ): 
		return os.path.isfile( str(self) )
	
	def isdir( self ): 
		return os.path.isdir( str(self) )


	# def endswith( self , *args ):

	# 	return any( str(self).endswith(i) for i in args )


	def exists( self ): 

		return os.path.exists( str(self) )



	########  ########    ###    ########  
	##     ## ##         ## ##   ##     ## 
	##     ## ##        ##   ##  ##     ## 
	########  ######   ##     ## ##     ## 
	##   ##   ##       ######### ##     ## 
	##    ##  ##       ##     ## ##     ## 
	##     ## ######## ##     ## ########  

		
	@contextmanager
	def rb( self ):
		with open( self , 'rb' ) as f:
			yield f
	@contextmanager			
	def wb( self ):
		self.parent().mkdir()
		with open( self , 'wb' ) as f:
			yield f
	@contextmanager
	def r( self ):
		with open( self , 'r' ) as f:
			yield f
	@contextmanager		
	def w( self ):
		self.parent().mkdir()
		with open( self , 'w' ) as f:
			yield f	

	@contextmanager		
	def a( self ):
		self.parent().mkdir()
		with open( self , 'a' ) as f:
			yield f	


	def read( self ):

		if self.isfile():

			with open( self , 'r' ) as f:
				data = f.read().replace( '\r\n' , '\n').rstrip() + '\n'

			return data

		return None

	def readlines( self ):

		if self.isfile():

			with open( self , 'r' ) as f:
				return f.readlines()
		
		return None


	def write( self , text ):

		with open( self , 'w' ) as f:
			f.write( text )



	 #######  ########   ######  
	##     ## ##     ## ##    ## 
	##     ## ##     ## ##       
	##     ## ########   ######  
	##     ## ##              ## 
	##     ## ##        ##    ## 
	 #######  ##         ######  


	def reveal(self):

		'Abre en el explorador de archivos el directorio'
		
		assert self.isdir()

		path = os.path.abspath( self )

		system = platform.system()

		if system == 'Windows':
			import webbrowser
			webbrowser.open( path )

		else:
						
			if system == 'Darwin':
				subprocess.call( [ 'open', path] )
			else:
				subprocess.call( [ 'xdg-open', path] )


	def chdir( self ):
		assert self.isdir()
		os.chdir( self )
		return self


	def mkdir(self , touch = False ):

		if not self.isdir():

			os.makedirs( str( self ) )
			log.debug( f' Created folder:\n\t{self}' )

		if touch:
			os.utime( self , None )
			
		return self


	def mkfile(self):

		if not self.isfile():
			
			self.parent().mkdir()
			open( self , 'a' ).close()
		
		return self


	def touch( self ):
		
		"""Si el archivo no existe lo crea, si existe actualiza 
		el timestamp y como resultado el sistema creera que el 
		archivo ha cambiado.
		"""

		self.parent().mkdir( touch = True )
		with open( self , 'a' ) as f:
			os.utime( self , None )
		return self


	 ######  ########    ###    ########  ######  
	##    ##    ##      ## ##      ##    ##    ## 
	##          ##     ##   ##     ##    ##       
	 ######     ##    ##     ##    ##     ######  
		  ##    ##    #########    ##          ## 
	##    ##    ##    ##     ##    ##    ##    ## 
	 ######     ##    ##     ##    ##     ######  


	def stats( self ): 
		stats = os.stat( str(self) )[:]
		return stats

	def atime( self ):
		return os.path.getatime(self)

	def adate( self ):
		
		dt = str( datetime.fromtimestamp( os.path.getatime(self) ) )
		return dt


	def mtime( self ):
		return os.path.getmtime(self)

	def mdate( self ):
		
		dt = str( datetime.fromtimestamp( os.path.getmtime(self) ) )
		return dt

	def datestamp( self ):

		return self.mdate().split()[0].replace('-','_')

	def timestamp( self ):

		return self.mdate().split()[1].split('.')[0].replace(':','_')



	def ctime( self ):
		return os.path.getctime(self)

	def cdate( self ):
		
		dt = str( datetime.fromtimestamp( os.path.getctime(self) ) )
		return dt

	def utime( self ):
		os.utime( self , None )

	def size( self ):
		return os.path.getsize( self )

	def age( self ):
		return time.time() - self.mtime()




	 ######      ###    ########  ########     ###     ######   ######## 
	##    ##    ## ##   ##     ## ##     ##   ## ##   ##    ##  ##       
	##         ##   ##  ##     ## ##     ##  ##   ##  ##        ##       
	##   #### ##     ## ########  ########  ##     ## ##   #### ######   
	##    ##  ######### ##   ##   ##     ## ######### ##    ##  ##       
	##    ##  ##     ## ##    ##  ##     ## ##     ## ##    ##  ##       
	 ######   ##     ## ##     ## ########  ##     ##  ######   ######## 


	def archive( self ):

		if self.exists():

			bname = f'{mdl.clock.time_string()}.{self.basename()}'

			trg = self.parent()( f'.archive/{mdl.clock.date_string()}' )( bname )

			self.cp( trg )

			log.info( f' Archived: {trg}' )
			
			return trg		



	def garbage( self ):

		if self.exists():

			bname = f'{mdl.clock.time_string()}.{self.basename()}'

			trg = self.parent()( f'.garbage/{mdl.clock.date_string()}' )( bname )

			self.mv( trg )

			log.info( f' Garbaged: {trg}' )
			
			return trg	





	 ######   #######  ########  ##    ## 
	##    ## ##     ## ##     ##  ##  ##  
	##       ##     ## ##     ##   ####   
	##       ##     ## ########     ##    
	##       ##     ## ##           ##    
	##    ## ##     ## ##           ##    
	#######   #######  ##           ##

	def copytree( self , dest , *args , **kwargs ):

		dest =  __mod__.Shell( dest , delegated = 1  )

		shutil.copytree( self , dest , *args , **kwargs )


	def rep( self , trg , delegated = 0 ):

		trg = __mod__.Shell( trg , delegated = delegated + 1  )

		if self.exists():
			
			trg.parent().mkdir()
			os.replace( self , trg )
			return trg


	def mv( self , trg , delegated = 0 ):

		'file to file'
		
		trg = __mod__.Shell( trg , delegated = delegated + 1  )

		if self.exists():

			trg.parent().mkdir()
			os.rename( self , trg )
			return trg


	def cp( self , trg , delegated = 0 ):

		assert self.exists() , f'No such file: {self}'

		trg = __mod__.Shell( trg , delegated = delegated + 1 )

		trg.parent().mkdir()

		shutil.copy( self , trg )
		shutil.copystat( self, trg )



	def cp2( self , trg , buffer = 32 , delegated = 0 ):

		'Buffer in megabytes'

		'Threaded version of copy'

		assert self.exists() , f'No such file: {self}'

		trg = __mod__.Shell( trg , delegated = delegated + 1 )		


		def thread( src = self , trg = trg ):

			thread = threading.current_thread()

			total = self.size() or 1

			lapse = time.time()

			done = 0

			with open(src, 'rb') as fin:
				with open(trg, 'wb') as fout:

					while 1:

						chunk = fin.read( buffer*1024*1024 )
						if not chunk: break

						fout.write( chunk )

						done += len( chunk )

						thread.progress = done*100//total

						log.info( f'PROGRESS {thread.progress}' )

			shutil.copystat( src , trg )

			log.info( f'LAPSE { time.time() - lapse }' )			

		thread = threading.Thread(target=thread, daemon=True)			

		thread.progress = 0
		thread.source = self
		thread.target = trg

		thread.start()

		return thread



	#### ##     ## ########  
	 ##  ###   ### ##     ## 
	 ##  #### #### ##     ## 
	 ##  ## ### ## ########  
	 ##  ##     ## ##        
	 ##  ##     ## ##        
	#### ##     ## ##        



	def imp( self , *args ):

		pass










	 ######   #######  ##     ## ########     ###    ########  ######## 
	##    ## ##     ## ###   ### ##     ##   ## ##   ##     ## ##       
	##       ##     ## #### #### ##     ##  ##   ##  ##     ## ##       
	##       ##     ## ## ### ## ########  ##     ## ########  ######   
	##       ##     ## ##     ## ##        ######### ##   ##   ##       
	##    ## ##     ## ##     ## ##        ##     ## ##    ##  ##       
	 ######   #######  ##     ## ##        ##     ## ##     ## ######## 


	# def same_file( self , other , delegated = 0 ):

	# 	other = __mod__.Shell( other , delegated = delegated + 1  )

	# 	if self.exists() 

	# 	assert self.exists() , f'No such file: {self}'

	# 	trg = __mod__.Shell( trg , delegated = delegated + 1 )

	# 	if trg.isfile():

	# 		if self.basename() == trg.basename() and self.mtime() == trg.mtime() and self.size() == trg.size():
				
	# 			return








	def same_exists( self , other , delegated = 0 ):

		other = __mod__.Shell( other , delegated = delegated + 1  )

		if self.exists() and other.exists():
			return True

		return False


	def same_mtime( self , other , delegated = 0 ):

		other = __mod__.Shell( other , delegated = delegated + 1  )

		if self.same_exists( other ):
			
			if self.mtime() == other.mtime():
				return True

		return False


	def same_size( self , other , delegated = 0 ):

		other = __mod__.Shell( other , delegated = delegated + 1  )

		if self.same_exists( other ):
			
			if self.size() == other.size():
				return True

		return False

	def same_md5( self , other , splits = 0 , delegated = 0 ):

		other = __mod__.Shell( other , delegated = delegated + 1  )

		if self.same_exists( other ):
			
			if self.md5( splits = splits ) == other.md5( splits = splits ):
				return True

		return False



	def md5( self , splits = 0 ):

		md5 = hashlib.md5()

		splits = abs(splits)

		with self.rb() as f:

			if splits == 0:

				md5.update( f.read() )

			else:

				idx = 0

				offset = self.size()//splits

				buffer = min( 1024 , offset )

				while 1:

					f.seek( idx * offset )
					chunk = f.read( buffer )

					md5.update(chunk)

					idx += 1

					if idx > splits:
						break 

		return str( md5.hexdigest() )


	def diff( self , other , delegated = 0 ):
		
		other = __mod__.Shell( other , delegated = delegated + 1  )

		diff = difflib.ndiff( self.readlines() , other.readlines() )

		return diff



	##     ## ######## ########   ######  
	##     ## ##       ##     ## ##    ## 
	##     ## ##       ##     ## ##       
	##     ## ######   ########   ######  
	 ##   ##  ##       ##   ##         ## 
	  ## ##   ##       ##    ##  ##    ## 
		###    ######## ##     ##  ######  


	def get_version_string( self  ):

		matches = re.findall( r'[/_.]v\d+' , self , re.IGNORECASE )

		return matches[-1] if matches else None

	def get_version_digits( self ):

		vs = self.get_version_string()

		if vs:

			return re.search(r"\d+", vs ).group()


	def get_version_pattern( self ):

		vs = self.get_version_string()
		
		if vs:

			vd = self.get_version_digits()

			# return vs.replace( vd , '{0:0%sd}' % len(vd) )

			return vs.replace( vd , '%'+'0%sd' % len(vd) )


	def get_version( self ):

		'integer version number'

		vd = self.get_version_digits()

		if vd:
			
			return int( vd )


	def set_version( self, version ):

		vs = self.get_version_string()

		if vs:		

			chunks = self.split( vs )

			vp = self.get_version_pattern()

			# new_version = vp.format( int( version ) )

			new_version = vp % ( int( version ) )

			return __mod__.Shell( new_version.join( chunks ) )

		return self


	def new_version( self ):

		versions = self.numeric_versions()

		new_version = versions[-1]+1 if versions else 1

		return self.set_version( new_version )


	def numeric_versions( self ):

		# tester = self.parent() if self.ext() else self

		version_string = self.get_version_string()

		if not version_string: return []

		tester = self.parent() if version_string in self.parent() else self

		pattern = tester.replace( version_string , '_*' )

		globs = mdl.shell( pattern ).glob()	

		versions = [ fn.get_version() for fn in globs if fn.get_version() != None ]

		res = sorted( list( set( versions ) ) )

		return res	


	def last_version( self ):

		versions = self.numeric_versions()

		if not versions: return self

		return self.set_version( versions[-1]  )


	def first_version( self ):

		versions = self.numeric_versions()

		if not versions: return self

		return self.set_version( versions[0]  )	



	def increment_version( self ):

		version = self.get_version()

		return self.set_version( version + 1  )


	def decrement_version( self ):

		version = self.get_version()

		version = max( version - 1 , 1 )

		return self.set_version( version )


	def next_version( self ):
		
		versions = self.numeric_versions()

		if not versions: return self

		cur_version = self.get_version()

		versions = [ v for v in versions if v > cur_version]

		if not versions: return self

		return self.set_version( versions[0] )



	def prev_version( self ):

		versions = self.numeric_versions()

		if not versions: return self

		cur_version = self.get_version()

		versions = [ v for v in versions if v < cur_version]

		if not versions: return self

		return self.set_version( versions[-1] )








	##      ##    ###    ##       ##    ## 
	##  ##  ##   ## ##   ##       ##   ##  
	##  ##  ##  ##   ##  ##       ##  ##   
	##  ##  ## ##     ## ##       #####    
	##  ##  ## ######### ##       ##  ##   
	##  ##  ## ##     ## ##       ##   ##  
	 ###  ###  ##     ## ######## ##    ## 


	def walk( self , topdown = True ):

		assert self.isdir(), 'Not such folder to walk: %s' % self 

		for P,D,F in os.walk( self , topdown = topdown ):

			P = type(self)(P)
			
			yield P,D,F



	def scan( self , pattern = None ): # 

		queue = [ self ]

		while queue:

			P = mdl.shell( queue.pop(0) )

			try:

				os.scandir( P )

			except:

				log.warn( f'!! Unable to scandir folder {P}' )
				continue			

			if pattern:

				F = sorted( [ i.basename() for i in P( pattern ).glob() ] )

			else:

				F = sorted( [ e.name for e in os.scandir( P ) if e.is_file() ] )
			
			D = sorted( [ e.name for e in os.scandir( P ) if e.is_dir() ] )

			yield P , D , F

			queue += [ P(d) for d in D ]



	def list_files( self ):
		for P,D,F in self.walk(): return F

	def list_folders( self , recursive = False ):
	
		for P,D,F in self.walk(): return D

	def listdir(self):
		return os.listdir( self )






	 ######   ##        #######  ########   ######  
	##    ##  ##       ##     ## ##     ## ##    ## 
	##        ##       ##     ## ##     ## ##       
	##   #### ##       ##     ## ########   ######  
	##    ##  ##       ##     ## ##     ##       ## 
	##    ##  ##       ##     ## ##     ## ##    ## 
	 ######   ########  #######  ########   ###### 



	def glob( self ):

		# assert self.parent().exists()

		# recursive = '**/' in self

		'replace seq padding for [0-9]*'
		pattern = r'(%+\d+d)|(#+)|(%d)'
		basename = re.sub( pattern , '[0-9]*' , self.basename() )
		
		path_pattern = self.parent()( basename )

		'iglob devuelve un iterador'
		iglob = glob.iglob( str( path_pattern )  ) # , recursive = recursive
		
		'ordenacion por longitud y luego por nombre'
		key = lambda item: (len(item),item)
		return sorted( [ __mod__.Shell(i) for i in iglob ] , key = key )


	def match( self , pattern ):

		return fnmatch.fnmatch( self, pattern)


	 ######  ########  #######   ######  
	##    ## ##       ##     ## ##    ## 
	##       ##       ##     ## ##       
	 ######  ######   ##     ##  ######  
		  ## ##       ##  ## ##       ## 
	##    ## ##       ##    ##  ##    ## 
	#######  ########  ##### ##  ######  


	def normalize_padding( self ):

		hashes = re.findall( r'(\#+)' , self )

		if hashes:
			patt = hashes[-1]
			repl = '%%0%dd' % len( patt )
	
			return mdl.shell( self.replace( patt , repl ) )

		return self


	def is_sequence( self ):

		return '%' in self.normalize_padding()


	def seq_frames( self , frame_range ):

		'frame_range is a seq of digits to replace in pattern'

		norm_path = self.normalize_padding()

		return [ mdl.shell( norm_path % f ) for f in frame_range ] if '%' in norm_path else [ self ]


	def scan_seqs( self ):

		queue = [ self ]

		while queue:

			P = mdl.shell( queue.pop(0) )

			with os.scandir( str( P ) ) as it:

				D = []

				F = []

				S = []

				temp = {}

				for entry in it:

					name = entry.name

					if entry.is_dir():
						D.append( name )
						continue

					digits = re.findall(r'\d+', name )

					if digits:

						padding = digits[-1]

						key = name.rsplit( padding , 1 )

						temp.setdefault( tuple( key ) , [] ).append( padding )

					else:

						F.append( name )


				for k,v in temp.items():

					if len(v) == 1:

						pattern = ''.join( ( k[0] , v[0] , k[1] ) )

						# S.append( ''.join( ( k[0] , v[0] , k[1] ) ) )

						pads = [ v[0] ]

					else:

						pattern = ''.join( ( k[0] , '#' , k[1] ) )

						pads = sorted( v )

					S.append(  ( pattern , pads[0] , pads[-1] )  )

				S = sorted( S )

				D = sorted( D )

				F = sorted( F )

				yield P,D,F,S

				queue += [ P( d ) for d in D ]


