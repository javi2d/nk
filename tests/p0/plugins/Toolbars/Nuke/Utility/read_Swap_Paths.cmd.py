

import mdl

__mod__ = mdl.uberModule()



import logging
log = logging.getLogger(__name__)

import nuke
import nk


def invoke( route = '' , shortcut = '*' ):


	for node in nuke.selectedNodes():

		frange = str( node.frameRange() )

		f = node['file'].value().strip()
		p = node['proxy'].value().strip()

		node['file'].fromUserText( f'{p} {frange}')
		node['proxy'].fromUserText( f'{f} {frange}' )


		# f = node['file'].toScript().strip()
		# p = node['proxy'].toScript().strip()

		# node.readKnobs( 'file {%s}' % p )
		# node.readKnobs( 'proxy {%s}' % f )

		# node['reload'].execute()