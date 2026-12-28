
#command

import nuke
import mdl
import nk

__mod__ = mdl.uberModule()

def invoke( route = '' , shortcut = '' ):
	print(3443)






def autolabel():

	label = nuke.thisNode()['label'].evaluate()

	msg = f'{__name__}\n{label}'

	return msg


def label():

	return 'jjjeeeejsj'


def double():

	return 50


def double_1():

	return nuke.frame()


def blur2_value():

	return 56 + nuke.frame()