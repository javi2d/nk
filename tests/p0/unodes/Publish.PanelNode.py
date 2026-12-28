



import sys
import mdl
import nuke
import nk

__mod__ = mdl.uberModule()

def invoke( route = f'Nuke/Panels/{__name__}' , shortcut = '' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )





def onBuild():

	'Publicar a las localizaciones mas comunes, de forma automatica'

	# with nk.Tab( 'Publish' ):

	nk.File_Knob('pub_path_0' ,  '' , flags = 'STARTLINE' )
	nk.PyScript_Knob( 'pub_copy_0' , 'pub' , flags = '-STARTLINE' )
	nk.PyScript_Knob( 'pub_show_0' , 'show' , flags = '-STARTLINE' )


	nk.File_Knob( 'pub_path_1' , '' , flags = 'STARTLINE' )
	nk.PyScript_Knob( 'pub_copy_1' , 'pub' , flags = '-STARTLINE' )
	nk.PyScript_Knob( 'pub_show_1' , 'show' , flags = '-STARTLINE' )

	# nk.Dependency( './Root.py' )



def knobChanged():

	

	node = nuke.thisNode()

	knob = nuke.thisKnob()

	kname = knob.name()

	if kname.startswith( 'pub_show_' ):

		print( 'hellosssssss' )
		
		idx = kname.split('_')[-1]
		path = node[ f'pub_path_{idx}' ].value()

		if path:

			path = mdl.shell( path )
			if path.isdir(): path.reveal()

	
	if kname.startswith( 'pub_copy_' ):

		idx = kname.split('_')[-1]
		path = node[ f'pub_path_{idx}' ].value()			

		if path:

			trg = mdl.shell( path )

			for rnode in nuke.selectedNodes():

				frames = rnode.frameRange().frames()
				
				fbp.publish.publish_copy( rnode , trg  )


