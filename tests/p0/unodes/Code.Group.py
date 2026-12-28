

import nk

__dep__ = 'Code.py'



def invoke( route = f'Nodes/Code/{__name__}' , shortcut = '' ):

	name = __name__.split('.')[0]

	nk.create_unode(  __name__ , f'name {name}'  )

