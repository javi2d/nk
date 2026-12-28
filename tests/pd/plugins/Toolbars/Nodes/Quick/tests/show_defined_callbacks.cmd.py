
import nuke
import mdl
import nk

params = { 
	
	'name'     : '',
	'shortcut' : '',

}

def invoke( route = '' , shortcut = '' ):

	adders = [ att for att in dir(nuke) if att.startswith( 'add' ) ]

	for att in adders:

		att = att.replace( 'add' , '' , 1 )

		att = att[0].lower() + att[1:] + 's'

		cbs = getattr( nuke , att , None )

		dicts = []

		lists = []

		other = []


		if cbs == None:
			pass

		elif isinstance( cbs , dict ):

			# print( att , cbs.keys() )

			dicts.append( att )


		elif isinstance( cbs , list ):

			# print( att , cbs )

			lists.append( att )

		else:

			other.append( att )

			# print( '!!!' , att , type( cbs ) )

		print( dicts )
		print( lists )
		print( other )





