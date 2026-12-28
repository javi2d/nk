

'logging'
import logging
log = logging.getLogger(__name__)

import os
import sys
import time

import nuke
import mdl
import nk


__mod__ = mdl.uberModule()


@nk.callback( 'onCreate' , 'Root' )
def root_onCreate():
	pass


