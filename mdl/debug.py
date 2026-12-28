




import logging
log = logging.getLogger(__name__)


import sys
import inspect
import traceback
import os
import time
import types
from pprint import pprint

import mdl

from contextlib import contextmanager

'Para manejo de errores y breakpoints'

def __call__( self , exclude = [] ):

	parent_frame = inspect.currentframe().f_back

	__mod__.debug_locals( parent_frame , exclude = exclude  )

TIMEGAP = 0

__mod__ = mdl.uberModule()


def debug_locals( parent_frame = None , sort = False , exclude = [] ):

	parent_frame = parent_frame or inspect.currentframe().f_back

	f_code = parent_frame.f_code

	header = f'>> {f_code.co_name} : {f_code.co_filename}, line {f_code.co_firstlineno} '

	private = []
	modules = []
	context = []

	locs = parent_frame.f_locals.items()

	if sort:

		locs = sorted( locs )


	for k,v in locs:

		if k in exclude:
			continue

		if k.startswith('_'):
			private.append( k )


		elif isinstance(v, mdl.UberModuleBase ):

			context.append( f'*{k}:  {repr(v)} ')


		elif isinstance(v, types.ModuleType):
			modules.append( k )

		elif k == 'self':

			for kk,vv in vars( v ).items():

				context.append( f'self.{kk} : {repr(vv)}')

		else:
			
			context.append( f'{k} :  {repr(v)} ')



	context_list = '\n\t'.join(context) 		

	log.info( f'\n\n\t{header}\n\n\tprivate : {private}\n\tmodules : {modules}\n\n\t{context_list}\n' )



def beacon( msg = '',  delegated = 0 ):

	frame = sys._getframe( 1 + delegated )		

	ctx_name = frame.f_code.co_name

	ctx_fname = frame.f_code.co_filename

	out =  f' Beacon: {msg} at {ctx_name} of {ctx_fname}'

	log.info( out )


def format_exception( tabs = 0 ):
	
	tabs = '\t'*tabs
	result = tabs + ('\n'+tabs).join( traceback.format_exc().split('\n') )
	result = result.replace('\t','    ')
	return result



def chain( inpath = '' ):

	chain = [ ( mdl.shell(i[1]).tail(2) , i[2] ) for i in reversed( inspect.stack()[1:] ) ] # if inpath in i[1] 
	return chain


def stack():

	return  '\n\t'.join( [ str(i) for i in  inspect.stack() ] )


def context( delegated = 0 ):

	frame = sys._getframe( 1 + delegated )

	f_code = frame.f_code

	ctx_name = frame.f_code.co_name

	ctx = frame.f_locals.items()


def caller( offset = 0 ):

	cur_info = inspect.getframeinfo( sys._getframe( 1 ) )

	caller_info = inspect.getframeinfo( sys._getframe( 2 + offset ) )

	log.debug( f' ! Caller: \n\n{cur_info.filename} -> "{cur_info.lineno}:{cur_info.function}"\n{caller_info.filename} -> "{caller_info.lineno}:{caller_info.function}"\n\n')



# error_msg = '''
# Error -> {exc_type.__name__}



# '''



# def except_hook( exc_type, exc_value, exc_traceback ):

# 	sys.__excepthook__(exc_type, exc_value, exc_traceback)

# 	tb_list = traceback.extract_tb( exc_traceback )

# 	print('''



# 	''')


# 	print( f'\n------\nError -> {exc_type.__name__} {exc_value}\n\t{tb_list[0]}\n------\n' )
	

# sys.excepthook = except_hook


