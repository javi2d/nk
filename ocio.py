


'logging'
import logging
log = logging.getLogger(__name__)

import sys
import time

import nuke
import mdl

import PyOpenColorIO as OCIO
import ocionuke

import re

CACHE = {}


__mod__ = mdl.uber.uberModule()


def get_colorspaces():

	p = nuke.root().knob('OCIOConfigPath')

	key = p.value() if p else ''

	res = __mod__.CACHE.setdefault( key , [] )	

	if not res:

		config = ocionuke.config.getOCIOConfig()

		cspaces = {}

		for cs in config.getColorSpaces():

			name = cs.getName()

			cspaces.setdefault( cs.getDescription() , [] ).append( name )
		
		# res = []

		for v in cspaces.values():

			item = sorted( v[1:] , key = len  )  + [ v[0] ]

			res.append( tuple( item ) )

		log.info( f'Loaded colorspaces {key}' )


	# ººprint( 7777 , res )


	return res



def found_cspace( cs ):

	if nuke.usingOcio():

		matches = [ i for i in __mod__.get_colorspaces() if cs in i ]
		return matches[0] if matches else None


	# if nuke.root()['colorManagement'].value() == 'Nuke':
	# 	return None

	# matches = [ i for i in __mod__.get_colorspaces() if cs in i ]
	# return matches[0] if matches else None


def get_long_colorspace( cs ):

	match = __mod__.found_cspace( cs )

	return match[-1] if match else cs


def get_short_colorspace( cs ):

	cs = __mod__.parse_colorspace( cs )


	match = __mod__.found_cspace( cs )

	return match[0] if match else cs


def parse_colorspace( value ):

	config = ocionuke.config.getOCIOConfig()

	cs = config.getColorSpaceFromFilepath( value )[0]

	# cs = config.parseColorSpaceFromString( value )

	return cs




