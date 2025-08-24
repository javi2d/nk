



import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import mdl
import nuke
import nk

import marshal
import pickle

import shelve


def __call__( self , *args , **kwargs ):

	return nk.label.font( *args , **kwargs )


__mod__ = mdl.uber.uberModule()



def set_temporal_label( node , message , timeout = 1 ):


	def thread( node = node , message = message ):

		'el formato lo aplica el caller'

		# message = __mod__.font( message , size = 6 , color = 'red' , bold = True )

		proc = lambda : node['autolabel'].setValue( repr( message ) )
		nuke.executeInMainThread( proc )	

		time.sleep( timeout )

		proc = lambda : node['autolabel'].setValue( None )
		nuke.executeInMainThread( proc )	

	mdl.mp.delegated_thread( f'temporal_label_{node.fullName()}' , thread )




def font( content , size = 3 , color = 'Cornsilk' , font = 'Consolas' , bg = None , bold = None , center = None  ):

	content = f'<font style="white-space:nowrap" size="{size}" color="{color}" face="{font}">{content}</font>'

	if bold:
		content = __mod__.bold( content )

	if bg:
		content =  __mod__.bg( content , bg )

	if center:
		content =  __mod__.center( content )

	return content


def bg( content , bg ):

	return f'<span style="background-color: {bg};">{content}</span>'


def bold( content ):

	return f'<b>{content}</b>'


def center( content ):

	return f'<center>{content}</center>'


def margin( content ):

	return f'<div style="margin-left: 200%;">{content}</div>'



def join_locals():

	frame = sys._getframe( 1 )

	labels = [ str(v) for k,v in frame.f_locals.items() if k.startswith('_') and v ]

	return '\n'.join( labels )



def name( **kwargs ):

	node = nuke.thisNode()

	content = node.fullName()

	return nk.label( content , **kwargs )


def basename(  **kwargs ):

	node = nuke.thisNode()
	
	path = nk.node.filename( node , replace = True )

	if path:

		content = path.basename()

		if path.isunder( nk.localize.localize_folder() ):

			content = f'{content}\n[loc]'

	else:

		content = '--'

	return nk.label( content , **kwargs )


def cspace( **kwargs ):

	node = nuke.thisNode()

	if node['raw'].value():

		CSPACE = 'raw'

	else:

		CSPACE = node['colorspace'].value()

	return nk.label( CSPACE , **kwargs )





CACHE = {}



def clear_label_cache():

	__mod__.CACHE.clear()



def get_values():

	node = nuke.thisNode()

	key = nk.script.script_path() , node.fullName()

	values = __mod__.CACHE.get( key , None )

	if not values or node.shown(): # or mdl.clock.elapsed( 20 , key ):

		values = node.firstFrame() , node.lastFrame() , node.width() , node.height() 

		# print( node.fullName() , values )

		__mod__.CACHE[ key ] = values

	return values	


def size(  **kwargs ):

	# return None

	values = __mod__.get_values()

	w,h = values[2], values[3]

	value = f'{w}x{h}'

	return nk.label( value , **kwargs ) 



def frange( **kwargs ):

	# return None
	
	values = __mod__.get_values()

	ff,lf = values[0], values[1]

	length = lf-ff+1

	value = f'{length}f ({ff}-{lf})'

	return nk.label( value , **kwargs ) 

	




