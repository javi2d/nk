
'Extension functions'

import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import nukescripts

import mdl
import nk

from contextlib import contextmanager


def __call__( self , content , *args , **kwargs ):

	return  __mod__.font_span( content , *args , **kwargs )



__mod__ = mdl.uberModule()


def set_temporal_label( node , message , timeout = 1 ):

	def thread( node = node , message = message ):

		'el formato lo aplica el caller'

		autolabel = node['autolabel']
		cur_value = autolabel.value()

		try:

			message = __mod__.font_span( message , size = 6 , color = 'red' , bold = True )

			proc = lambda : autolabel.setValue( repr( message ) )
			nuke.executeInMainThread( proc )	

			time.sleep( timeout )

		finally:

			proc = lambda : autolabel.setValue( cur_value or None )
			nuke.executeInMainThread( proc )	

	mdl.mp.delegated_thread( f'temporal_label_{node.fullName()}' , thread )	




'Mirar que esto funcione en tools'

def set_temporal_label2( node , message , timeout = 1 ):

	def thread( node = node , message = message ):

		'el formato lo aplica el caller'

		label_value = nuke.value( 'label' )

		autolabel_value = nuke.value( 'autolabel' )

		try:

			message = nk.label.font_span( message , size = 6 , color = 'red' , bold = True )

			proc = lambda : label.fromScript( repr( message ) )
			nuke.executeInMainThread( proc )

			proc = lambda : label.fromScript( repr( message ) )
			nuke.executeInMainThread( proc )	




			time.sleep( timeout )

		finally:

			proc = lambda : label.fromScript( cur_value )
			nuke.executeInMainThread( proc )	

	mdl.mp.delegated_thread( f'temporal_label_{node.fullName()}' , thread )	




def join_locals():

	frame = sys._getframe( 1 )

	labels = [ str(v) for k,v in frame.f_locals.items() if k.startswith('_') and v ]

	content = '\n'.join( labels )

	'<br>'

	return content





'Este es el proc que se ejecuta en generic para procesar los autolabels'

def build_autolabel( results ):

	items = tuple( ( '\n'.join(r) if isinstance(r, tuple) else r ) for r in results if r )

	if not items:
		return None

	'se ha eliminado la salida automatica de nombre de aqui'

	'add node label'

	label = ( nuke.thisNode()['label'].evaluate() or '' ).strip()
	
	if label:
		
		items += ( nk.label( label , bg = 'DarkSlateGray' ) , )


	content = '\n'.join( items )

	autolabel = f'<div style="white-space:nowrap;text-align:center;">{content}</div>'
	

	# mdl.debug()

	return autolabel







##     ## ######## ##     ## ##       
##     ##    ##    ###   ### ##       
##     ##    ##    #### #### ##       
#########    ##    ## ### ## ##       
##     ##    ##    ##     ## ##       
##     ##    ##    ##     ## ##       
##     ##    ##    ##     ## ######## 



def div( content , font = 'Consolas', nowrap = True , center = True ):
	
	style = '' # f'font-family:{font};font-size:2;'

	if nowrap: style += 'white-space:nowrap; '

	if center: style += f'text-align:center; '

	return f'<div style="{style}">{content}</div>'


def font_span( content , size = 3 , color = 'Cornsilk' , font = 'Consolas' , bg = None , bold = None , nowrap = True ):
	
	props = f'size="{size}" color="{color}" face="{font}"'

	style = ''

	if bg: style += f'background-color:{bg}; '

	if bold: style += 'font-weight: bold; '

	if nowrap: style += 'white-space:nowrap; '
	
	return f'<span style="{style}"><font {props}>{content}</font></span>'	




##     ##    ###    ##       ##     ## ########  ######  
##     ##   ## ##   ##       ##     ## ##       ##    ## 
##     ##  ##   ##  ##       ##     ## ##       ##       
##     ## ##     ## ##       ##     ## ######    ######  
 ##   ##  ######### ##       ##     ## ##             ## 
  ## ##   ##     ## ##       ##     ## ##       ##    ## 
   ###    ##     ## ########  #######  ########  ######  



def frange( **kwargs ):

	node = nuke.thisNode()

	ff,lf = node.firstFrame() , node.lastFrame()

	return nk.label( f'{ff}-{lf}' , **kwargs )



def size( **kwargs ):

	node = nuke.thisNode()

	w,h = node.width() , node.height()

	return nk.label( f'{w}x{h}' , **kwargs )


def cspace( **kwargs ):

	node = nuke.thisNode()

	cs = 'raw' if node['raw'].value() else node['colorspace'].value()

	return nk.label( cs , **kwargs )


def name( **kwargs ):

	kwargs.setdefault( 'size' , 2 )

	name = nuke.thisNode().name()

	return nk.label( name , **kwargs )


def full_name( **kwargs ):

	kwargs.setdefault( 'size' , 2 )

	name = nuke.thisNode().fullName()
	
	return nk.label( name , **kwargs )


def value( route , **kwargs ):

	value = nuke.value( route )

	return nk.label( value , **kwargs )



