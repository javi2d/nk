
# user node

import logging
log = logging.getLogger(__name__)


import nuke
import mdl
import nk


__mod__ = mdl.uberModule()


def invoke( route = f'Nodes/Dev/{__name__}' , shortcut = '' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )



def onBuild():

	with nk.Tab('test'):

		# nk.Range_Knob( 'range' , value = [0.2, 0.5, .7] )
		'pierde la gui'

		k = nk.Keyer_Knob( 'keyer' )
		k.setValue( [.2 ,.3 , .5 ,.8] )



	# with nk.Tab( 'Safe' ):	

	# 	nk.Range_Knob( 'range' )
	# 	nk.Disable_Knob( 'disable')
	# 	nk.Format_Knob( 'format')

	# 	nk.Keyer_Knob( 'keyer')

	# 	nk.Link_Knob('link')

	# 	nk.Font_Knob( 'font')

	# 	nk.FreeType_Knob('freetype')

	# 	nk.Histogram_Knob('histogram')

	# 	nk.SceneGraph_Knob( 'scenegraph' , '' , '' )
		
	# 	nk.SceneView_Knob( 'sceneview' , '' , [] )

	# 	nk.ParticleChannels_Knob('particleChan')

	# 	nk.ViewView_Knob('viewview')	



	# nk.Tab_Knob('tab')

	# nk.BeginTabGroup_Knob()

	# nk.Tab_Knob('tab')
	# nk.Tab_Knob('tab')

	# nk.EndTabGroup_Knob()

	# with nk.Tab( 'Con params' ):

	# 	nk.OneView_Knob('oneview')		

	# 	nk.Pulldown_Knob('pulldown')

	# 	nk.Bitmask_Knob( 'bitmask')
	# 	nk.Radio_Knob( 'radio')
		
		
	# 	nk.Enumeration_Knob( 'enum')
	# 	nk.EditableEnumeration_Knob( 'editableEnum')

	# 	nk.CascadingEnumeration_Knob('Cascading')


	# with nk.Tab( 'Basic Types' ):

	# 	nk.Int_Knob( 'int' )
	# 	nk.Double_Knob('double')
	# 	nk.Unsigned_Knob( 'unsigned')
	# 	nk.Boolean_Knob( 'boolean')


	# with nk.Tab( 'Text' ):

	# 	nk.PathExpression_Knob('pathexpe')
	# 	nk.Path_Knob('path')
	# 	nk.Help_Knob('help')
	# 	nk.File_Knob('file')
	# 	nk.Text_Knob('text')

	# 	nk.String_Knob('string')
	# 	nk.Password_Knob('pass')

	# 	nk.MultiView_Knob('multiview')

	# with nk.Tab( 'Color' ):

	# 	nk.ChannelMask_Knob('chamask')
	# 	nk.Channel_Knob('chan')
	# 	nk.ColorChip_Knob('colorchip')
	# 	nk.Color_Knob('color')
	# 	nk.Eyedropper_Knob('Eyedropper')


	# with nk.Tab( 'Array' ):
		
	# 	nk.Transform2d_Knob('Transform2d')


	# 	nk.Scale_Knob('scale')

	# 	nk.Array_Knob('Array')
	# 	nk.IArray_Knob('IArray')
	# 	nk.BBox_Knob('BBox')

	# 	nk.Box3_Knob('Box3')
	# 	nk.UV_Knob('UV')
	# 	nk.Vec2_Knob('Vec2')
	# 	nk.Vec3_Knob('vec3')
	# 	nk.Vec4_Knob('vec4')
	# 	nk.WH_Knob('wh')
	# 	nk.XYZ_Knob('xyz')
	# 	nk.XY_Knob('xy')

	# with nk.Tab( 'Code' ):

	# 	nk.EvalString_Knob('EvalString')

	# 	nk.Script_Knob('Script')

	# 	nk.PyScript_Knob('PyScript')

	# 	nk.Multiline_Eval_String_Knob('Multiline_Eval_String')




	# with nk.Tab( 'UnSafe' ):	

	# # Unsafe

	# 	nk.LookupCurves_Knob('LookupCurves_Knob')
	# 	nk.Axis_Knob('Axis_Knob')
	# 	nk.Gsv_Knob('Gsv_Knob')


	# # Not Allowed

	# 	nk.GeoSelect_Knob('GeoSelect_Knob')
	# 	nk.Obsolete_Knob('Obsolete_Knob')



def onCreate():

	node = nuke.thisNode()

	node['User'].setFlag( nuke.INVISIBLE )

	print( f'Created {node.fullName()}' )



def knobChanged():
	pass


def press_me():
	print( 'Button Pressed!' )


