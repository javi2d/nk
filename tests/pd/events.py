

'logging'
import logging
log = logging.getLogger(__name__)

import mdl
import nuke
import nk

import os
import sys
import time




__mod__ = mdl.uberModule()



# @nk.callback( 'defaultColorspaceMapper')
def global_csMapper( colorspaceName, dataTypeHint ):

	retString = colorspaceName

	root = nuke.thisRoot() 

	def getKnobValue( knobName ) : 
		
		try: 
			knob = root[ knobName ] 
		
		except ValueError: 
			raise ColorspaceLookupError 
		
		return knob.value() 

	if dataTypeHint   == nuke.MONITOR: #  0 = LUT::MONITOR 
		retString = getKnobValue( "monitorLut" ) 
	elif dataTypeHint == nuke.VIEWER: #  1 = LUT::VIEWER 
		pass 
	elif dataTypeHint == nuke.INT8: #  2 = LUT::INT8 
		retString = getKnobValue( "int8Lut" ) 
	elif dataTypeHint == nuke.INT16: #  3 = LUT::INT16 
		retString = getKnobValue( "int16Lut" ) 
	elif dataTypeHint == nuke.LOG: #  4 = LUT::LOG 
		retString = getKnobValue( "logLut" ) 
	elif dataTypeHint == nuke.FLOAT: #  5 = LUT::FLOAT 
		retString = getKnobValue( "floatLut" ) 
	
	return retString 





# @nk.callback( 'beforeRender')
# def render_addBeforeRender():

# 	log.debug( 'Before Render !!!!!!!!!!!!!!!!' )


# @nk.callback( 'knobChanged' )
# def test_knobChanged():
# 	print(888888)



# if not nuke.GUI:

# @nk.callback( 'beforeBackgroundRender')
# def render_addBeforeBackgroundRender( context ):

# 	log.debug( 'Before Bg Render ?????????????????' )

# 	print( 1 , context )
