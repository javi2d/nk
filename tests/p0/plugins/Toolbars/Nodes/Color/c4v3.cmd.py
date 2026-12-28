
import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk

__mod__ = mdl.uberModule()


def invoke( route = 'c4v3' , shortcut = 'c' ):
	pass


def reset( suffix ):

	matte_values = '''
	matte_bpoint 0
	matte_wpoint 1
	matte_center 1
	matte_expand 1
	'''

	color_values = '''
	*_add 0
	*_lift 0
	*_mult 1
	*_gamma 1
	*_tint 0.25
	*_saturation 1
	*_hue_rotation 0
	*_brightness 1
	'''

	if suffix == 'matte':
		values = matte_values
	
	elif suffix == 'color':

		values = ''
		for r in ['master','shadows','midtones','highlights']:
			values += color_values.replace('*',r)

	else:

		values = color_values.replace('*',suffix)

	print('Resetting %s' % suffix)
	nuke.thisNode().readKnobs( values )



