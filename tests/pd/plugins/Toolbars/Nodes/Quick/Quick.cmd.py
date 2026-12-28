# -*- coding: utf-8 -*-

import sys
import os

import re
import io
import __main__

import nuke
import mdl
import nk

import nukescripts

from pprint import pprint

from PySide6 import  QtWidgets, QtGui, QtCore
from nukescripts.pythonhighlighter import PythonHighlighter


__mod__ = mdl.uberModule()


def invoke( route = 'Quick Commmand', shortcut = 'q' ):

	# pprint( nuke.plugins() )

	pprint( nuke.pluginPath() )



def invoke1():

	for k,m in sys.modules.items():

		if hasattr( m,'__file__') and m.__file__ and m.__file__.endswith('__init__.py'):

			print( k , mdl.shell( m.__file__ ) )

