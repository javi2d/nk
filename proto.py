





import logging
log = logging.getLogger(__name__)

import sys
import time


import nuke
import mdl
import nk

import nukescripts

import inspect
import types


import copy
from contextlib import contextmanager

import pprint


def __call__( self , fun ):

	setattr( nk , fun.__name__ , fun )

	# __mod__.USER_PROTO[ fun.__name__ ] = fun


# USER_PROTO = {}

__mod__ = mdl.uberModule()



########  ########   #######  ########  #######  
##     ## ##     ## ##     ##    ##    ##     ## 
##     ## ##     ## ##     ##    ##    ##     ## 
########  ########  ##     ##    ##    ##     ## 
##        ##   ##   ##     ##    ##    ##     ## 
##        ##    ##  ##     ##    ##    ##     ## 
##        ##     ##  #######     ##     #######  



def get_proto_knob( knob_type_name ):

	_knob = getattr( nuke , knob_type_name )

	def proto_knob( name = '' , label = None , value = None ,  flags = '' , tooltip = '' ):

		label = name if label is None else label

		if _knob in ( nuke.LookupCurves_Knob , nuke.Axis_Knob , nuke.Gsv_Knob ):

			msg = f'! {_knob.__name__} Usafe knob type.'
			msg = f'<font size="4" color="red" face="Consolas">{msg}</font>'

			knob = nuke.Text_Knob( '' , None , msg )

		elif _knob in ( nuke.GeoSelect_Knob , nuke.Obsolete_Knob ):

			msg = f'! {_knob.__name__} Not allowed knob type.'
			msg = f'<font size="4" color="red" face="Consolas">{msg}</font>'
			
			knob = nuke.Text_Knob( '' , None , msg )

		else:

			if value == None:

				'default values'

				if _knob == nuke.Pulldown_Knob:
					value = { '' : '' } #

				elif issubclass( _knob , nuke.Enumeration_Knob ):
					value = []


			knob = _knob( name , label ) if value == None else _knob( name , label , value )


			for flag in [ i for i in flags.split() if i ]:

				if flag.startswith('-'):
					knob.clearFlag( getattr( nuke , flag[1:] ) )
				else:
					knob.setFlag( getattr( nuke , flag ) )
			
			knob.setTooltip( tooltip )

		knobs = __mod__.caller_knobs()

		knobs.append(  knob )

		return knob

	return proto_knob









########  ########   #######  ########  #######     ######## ##     ## ######## ########     ###    
##     ## ##     ## ##     ##    ##    ##     ##    ##        ##   ##     ##    ##     ##   ## ##   
##     ## ##     ## ##     ##    ##    ##     ##    ##         ## ##      ##    ##     ##  ##   ##  
########  ########  ##     ##    ##    ##     ##    ######      ###       ##    ########  ##     ## 
##        ##   ##   ##     ##    ##    ##     ##    ##         ## ##      ##    ##   ##   ######### 
##        ##    ##  ##     ##    ##    ##     ##    ##        ##   ##     ##    ##    ##  ##     ## 
##        ##     ##  #######     ##     #######     ######## ##     ##    ##    ##     ## ##     ## 






# def export_extra_proto_knobs( fun ):
	
# 	[ setattr( nk , att , func ) for att,func in fun().items() ]


# def knob_context():

# 	'Devuelve el contexto dentro de la clase Knobs, no se puede subir mas a nivel evaluacion'

# 	return sys._getframe( 2 ).f_locals


def caller_module( offset = 0 ):

	__mod__.__mod__

	return inspect.getmodule( sys._getframe( offset + 2 ) )


def caller_knobs():

	match = [ f for f in inspect.stack() if f.function == 'onBuild' ]

	assert match , '"onBuild" not found in stack'

	umod = inspect.getmodule( match[0].frame )

	knobs = vars( umod ).setdefault( '__knobs__' , [] )

	return knobs


	print( 9999 , match[0].frame , umod )

	print( [ f.function for f in inspect.stack() ] )



# @export_extra_proto_knobs
def get_extra_proto_knobs():

	'Dev knobs'

	def Tester():

		__mod__.caller_knobs()


	@contextmanager
	def CTester():

		__mod__.caller_knobs()

		yield



	def Rebuild():

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.PyScript_Knob( '' , 'dev:rebuild' , "nk.nscript.rebuild_node( nuke.thisNode() )" ) )		


	def ShowAllKnobs():

		knobs = __mod__.caller_knobs()
	
		knobs.append( nuke.PyScript_Knob( '' , 'dev:showAll' , "[ k.clearFlag( nuke.INVISIBLE ) for k in nuke.thisNode().allKnobs() ]" ) )		


	'User Knobs'

	def Sep():

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.Text_Knob( '' , '' , '' ) )
	 


	def Section( label , size = 4 , color = 'Cornsilk' , font = 'Consolas' ):

		knobs = __mod__.caller_knobs()

		html = f'<font size="{size}" color="{color}" face="{font}">{label}</font>'

		knobs.append( nuke.Text_Knob( '' , '' , ' ' ) )
		knobs.append( nuke.Text_Knob( '' , html , ' ' ) )  
		knobs.append( nuke.Text_Knob( '' , '' , '' ) )


	def Label( label , size = 4 , color = 'Cornsilk' , font = 'Consolas' ):

		knobs = __mod__.caller_knobs()

		html = f'<font size="{size}" color="{color}" face="{font}">{label}</font>'

		knobs.append( nuke.Text_Knob( '' , '' , ' ' ) )
		knobs.append( nuke.Text_Knob( '' , '' , html ) )  
		knobs.append( nuke.Text_Knob( '' , '' , '' ) )




	def Space_Knob():

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.Text_Knob( '' , '' , ' ' ) )  


	def Error_Knob( msg ):

		knobs = __mod__.caller_knobs()

		msg = label = f'<font size="4" color="red" face="Consolas">{msg}</font>'
		return nuke.Text_Knob( '' , None , msg )


	def TabBeginGroup_Knob( label = None ):

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.Tab_Knob( '' , label , nuke.TABBEGINGROUP ) )


	def TabEndGroup_Knob( label = None ):

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.Tab_Knob( '' , label , nuke.TABENDGROUP ) )


	def BeginTabGroup_Knob():

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.BeginTabGroup_Knob() )


	def EndTabGroup_Knob():

		knobs = __mod__.caller_knobs()

		knobs.append( nuke.EndTabGroup_Knob() )



	@contextmanager
	def Tab( label = None ):

		knobs = __mod__.caller_knobs()

		tab_knob = nuke.Tab_Knob( label , label )
		
		knobs.append( tab_knob )

		yield tab_knob

		# mod.__knobs__.append( nuke.EndTabGroup_Knob() )


	@contextmanager
	def TabGroup():

		knobs = __mod__.caller_knobs()

		tab_knob = nuke.BeginTabGroup_Knob()
		
		knobs.append( tab_knob )

		yield tab_knob

		knobs.append( nuke.EndTabGroup_Knob() )



	@contextmanager
	def KnobGroup( label = None , closed = False ):

		knobs = __mod__.caller_knobs()

		tab_knob = nuke.Tab_Knob( '' , label , nuke.TABBEGINGROUP )
		
		knobs.append( tab_knob )

		yield tab_knob

		knobs.append( nuke.Tab_Knob( '' , None , nuke.TABENDGROUP ) )



	return locals()	










#def init():

NUKE_KNOB_TYPES = [ k for k in vars( nuke ).keys() if k.endswith( '_Knob' ) or k == 'PythonKnob' ]

# exclude = 'Obsolete_Knob Axis_Knob GeoSelect_Knob'.split()

'knobs que define nuke'
[ setattr( nk , att , __mod__.get_proto_knob( att ) ) for att in NUKE_KNOB_TYPES  ]	 # if att not in exclude

'extra knobs syntactic sugar'
[ setattr( nk , att , fun ) for att,fun in __mod__.get_extra_proto_knobs().items() ]

# 'knobs definido por el usuario'
# [ setattr( nk , att , fun ) for att,fun in __mod__.USER_PROTO.items() ]







# __mod__.init()


# 'PySide'

# def PyEditor_Knob( name , label ):

# 	knobs = __mod__.caller_knobs()

# 	knob = nuke.PyCustom_Knob( name , label , "nk.proto.MiKnobBasico()" )

# 	knobs.append( knob )	