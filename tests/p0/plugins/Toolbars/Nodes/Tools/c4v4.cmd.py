
import nuke
import mdl
import nk

params = { 
	
	'name'     : '',
	'shortcut' : '',

}

def invoke( route = '' , shortcut = '' ):
	pass


def callback( cbname = None ):

	node = nuke.thisNode()

	if cbname == 'autolabel':

		return 'c4'

	else:

		'knob callbacks'

		kname = nuke.thisKnob().name()

		if kname.endswith('_reset'):

			__mod__.reset( kname.split('_')[0] )


		if kname == 'sample':

			cvt = nuke.toNode('cvt')

			print( cvt )

			nuke.execute( cvt , nuke.frame() , nuke.frame() )


			max_pix = sum( cvt['maxlumapixvalue'].value() )/3

			min_pix = sum( cvt['minlumapixvalue'].value() )/3


			node['matte_bpoint'].setValue( min_pix )
			node['matte_wpoint'].setValue( max_pix )

			mdl.debug()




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