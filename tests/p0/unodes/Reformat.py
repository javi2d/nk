

import nk
import mdl
import nuke


__mod__ = mdl.uberModule()


def autolabel():

	_size   = nk.label.size()

	return nk.label.join_locals()

