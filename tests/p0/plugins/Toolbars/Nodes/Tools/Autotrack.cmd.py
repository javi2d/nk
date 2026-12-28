
import nuke
import mdl
import nk



def invoke( route = 'AT Autotrack' , shortcut = '' ):
	pass



def autotrack():

	group = nuke.thisGroup()

	assert group.input(0) and group.input(1) , 'All inputs should be connected'

	sampler = nuke.toNode( 'sampler' )

	tracker = nuke.toNode( 'tracker' )

	with nuke.thisParent():
		
		cp = nuke.createNode( 'CornerPin2D' )

		
	with group:

		for kn in 'to1 to2 to3 to4'.split():

			pos = group[kn].x() , group[kn].y()

			reconcile = nuke.toNode( f'{kn}_reconcile' )

			r = sampler.sample( 'red' , *pos )
			g = sampler.sample( 'green' , *pos )
			b = sampler.sample( 'blue' , *pos )
			
			reconcile['point'].setValue( (r,g,b) )

			out = reconcile['output']

			ff,lf = nuke.root().firstFrame() , nuke.root().lastFrame() 

			v = out.getValueAt( nuke.frame() )

			for i in range( 2 ):

				cp[kn.replace('to','from')].setValueAt( v[i] , nuke.frame() , i )

			cpk = cp[kn]

			cpk.setAnimated()

			for f in range(ff,lf+1):

				v = out.getValueAt( f )

				for i in range( 2 ):

					cpk.setValueAt( v[i] , f , i )


	nuke.nodeCopy( '%clipboard%' )
	cp2 = nuke.nodePaste( '%clipboard%' )

	# cp2['']

	cp['label'].setValue( f'STAB\n{group.fullName()} :: {nuke.frame()}' )

	cp2['label'].setValue( f'MATCH\n{group.fullName()} :: {nuke.frame()}' )

	cp2['filter'].setExpression( f'{cp.fullName()}.filter' )

	cp.autoplace()

	cp['invert'].setValue( True )

	cp.setInput( 0 , None )

	


















def _autotrack():

	button = nuke.thisKnob().name()

	group = nuke.thisGroup()


	if button in 'pin_linked set_ref'.split():

		deps = group.dependent( nuke.EXPRESSIONS )

		if deps:
			if not nuke.ask( f'Override current [ {len(deps)} ] linked pins? ' ):
				return


	sampler = nuke.toNode( 'sampler' )

	tracker = nuke.toNode( 'tracker' )

	if button in 'pin pin_linked'.split():

		with nuke.thisParent():
			cp = nuke.createNode( 'CornerPin2D' )

			cp['label'].setValue( f'{group.fullName()} :: [value {group.fullName()}.ref_frame]' )



	with group:

		for kn in 'to1 to2 to3 to4'.split():

			pos = group[kn].x() , group[kn].y()

			reconcile = nuke.toNode( f'{kn}_reconcile' )

			r = sampler.sample( 'red' , *pos )
			g = sampler.sample( 'green' , *pos )
			b = sampler.sample( 'blue' , *pos )
			
			reconcile['point'].setValue( (r,g,b) )

			out = reconcile['output']

			ff,lf = nuke.root().firstFrame() , nuke.root().lastFrame() 

			v = out.getValueAt( nuke.frame() )

			if button == 'pin':

				for i in range( 2 ):

					cp[kn.replace('to','from')].setValueAt( v[i] , nuke.frame() , i )

				cpk = cp[kn]

				cpk.setAnimated()

				for f in range(ff,lf+1):

					v = out.getValueAt( f )

					for i in range( 2 ):

						cpk.setValueAt( v[i] , f , i )

			if button == 'pin_linked':

				for i , axis in enumerate( ['x','y'] ):

					exp = f'{reconcile.fullName()}.output.{axis}'

					exp_frame = f'{group.fullName()}.ref_frame'  

					knob = cp[kn.replace('to','from')]

					knob.setExpression( exp + f'({exp_frame})' , i )

					knob.clearFlag( nuke.INTERACTIVE )

					knob = cp[kn]

					knob.setExpression( exp , i )

					knob.clearFlag( nuke.INTERACTIVE )
					

			if button in 'pin_linked set_ref':

				group['ref_frame'].setValue( nuke.frame() )
