


'funciones de data, memoria disco etc timeout_data'


import logging
log = logging.getLogger(__name__)

import sys
import time
import shutil
import os

import pickle
import marshal


from contextlib import contextmanager

import mdl

import sqlite3
import random

import json

import threading
LOCK = threading.RLock()


MEM_DATA = {}

CONNECTIONS = {}


def __call__( self, path , *args , **kwargs ):

	path = mdl.shell( path , delegated = 1 )

	if path.ext() == '.json':

		db = __mod__.JSON_Database( path , *args , **kwargs )

	else:
		
		db = __mod__.SQL_Database( path , *args , **kwargs )
	
	return db




__mod__ = mdl.uberModule()




@contextmanager				
def mem_data( tag , dtype ):

	with __mod__.LOCK:

		data = __mod__.MEM_DATA.setdefault( tag , dtype() )

		assert isinstance( data , dtype ) , f'Invalid data type of data {self.tag} is {type(data)} should be {dtype}'

		yield data


class LockTimeoutError(Exception):
	"""Se lanza cuando no se puede adquirir el lock exclusivo"""
	pass


class Data:
	pass



class SQL_Database:
	
	def __init__( self , path , default = None , timeout = 10, tryouts = 10 ):
		
		self.path    = mdl.shell( path, delegated=1 ) 
		self.timeout = timeout
		self.tryouts = tryouts
		self.default = default or Data()

		'initialize'

		if not self.path.isfile():

			self.path.parent().mkdir()


		conn = self.conn()

		conn.execute('PRAGMA journal_mode=WAL')
		conn.execute('PRAGMA wal_autocheckpoint=1000')
		conn.execute('PRAGMA synchronous=NORMAL')

		conn.execute('PRAGMA cache_size=-10000')    # KB de cache (negativo = KB)
		conn.execute('PRAGMA temp_store=MEMORY')    # Tablas temporales en RAM
		conn.execute('PRAGMA mmap_size=268435456')  # 256MB mmap para lecturas rápidas
		conn.execute('PRAGMA page_size=4096')       # Tamaño óptimo de página
		conn.execute('PRAGMA locking_mode=NORMAL')  # Liberar locks rápido

		conn.execute('''
			CREATE TABLE IF NOT EXISTS storage (
				id INTEGER PRIMARY KEY CHECK (id = 1),
				data BLOB
			)''')

		conn.commit()
		conn.close()

		log.info( f' Initialized Datafile {self.path}' )		



	def conn( self , write=False ):

		conn = sqlite3.connect(self.path, timeout=self.timeout, check_same_thread=False, isolation_level= ( 'DEFERRED' if not write else None )  )

		if write:

			for attempt in range(self.tryouts):
				
				try:

					# conn.execute('BEGIN EXCLUSIVE')
					conn.execute('BEGIN IMMEDIATE')

					break

				except sqlite3.OperationalError:
					
					if attempt == self.tryouts - 1:
						
						raise LockTimeoutError( f"Unable to adquire db lock after {self.tryouts} tryouts" )

					time.sleep(0.05 * (2 ** attempt))

		return conn


	def load( self , conn ):

		'deserialize'

		cursor = conn.execute('SELECT data FROM storage WHERE id = 1')
		result = cursor.fetchone()
		
		if result == None: 

			data = self.default

		else:

			try:	
				data = pickle.loads( result[0] )
			except pickle.UnpicklingError as e:
				raise ValueError(f"Failed to deserialize data from database {self.path}: {e}")

		if type(data) != type(self.default):

			log.warn( f' Resetting Database to default value {self.default}' )
			data = self.default

		return data 



	def read( self ):

		conn = self.conn( write = False )

		try:
			data = self.load( conn )
			return data

		finally:	
			conn.close()




	@contextmanager
	def write(self):

		lapse = time.perf_counter()

		conn = self.conn( write = True )

		try:
			
			data = self.load( conn )
	
			yield data
			
			'write'
			serialized = pickle.dumps(data)
			conn.execute( 'INSERT OR REPLACE INTO storage (id, data) VALUES (1, ?)', (serialized,) )
			conn.commit()
			
		except Exception:
			conn.rollback()
			raise
		
		finally:
			conn.close()




		# log.debug( f' DB Access {self.path} {time.perf_counter()-lapse}' )






class JSON_Database:
	
	def __init__( self , path , timeout = 10 , age_limit = 20 ):
		
		self.path = mdl.shell( path , delegated = True )

		self.lock_path = self.path + '.lock'

		self.age_limit = age_limit

		self.timeout = timeout


	def adquire_lock( self ):
		
		lapse = time.time()

		while ( time.time() - lapse ) < self.timeout:

			try:
				os.mkdir( self.lock_path )
				return True
			
			except FileExistsError:

				age = time.time() - self.lock_path.mtime()

				if age > self.age_limit:

					try:
						os.rmdir( self.lock_path )
					except OSError:
						pass

				else:
					
					time.sleep( .5 )
		
		raise TimeoutError( f'Unable to adquire lock of {self.path}' )
		

	def release_lock( self ):

		try:
			os.rmdir( self.lock_path )
		except OSError:
			pass


	def load( self ):

		data = {}
		
		if self.path.exists():

			with open( self.path, "r", encoding="utf-8") as f:
				try:
					json_data = json.load(f)
				except json.JSONDecodeError:
					pass  # Si el archivo está vacío o corrupto por alguna razón previa
		
			data.update( json_data )

		return data


	def clear( self ):

		self.adquire_lock()

		try:
			self.dump( {} )

		finally:
			self.release_lock()


	def dump( self , data ):

		lapse = time.time()

		tmp = self.path + '.cache'

		with open( tmp, "w", encoding="utf-8") as f:

			json.dump( data , f, indent=4, ensure_ascii=False)		
			f.flush()
			os.fsync(f.fileno())

		os.replace( tmp, self.path )


	def read( self ):

		return self.load()

	@contextmanager
	def write( self ):

		self.adquire_lock()

		try:

			data = self.load()

			yield data

			self.dump( data )

		finally:

			self.release_lock()