
# Unode

import logging
log = logging.getLogger(__name__)

import nuke
import mdl
import nk

from nukescripts.pythonhighlighter import PythonHighlighter
from PySide6 import QtCore, QtGui, QtWidgets  # o PySide6 en Nuke 16+


CONS = 10


__mod__ = mdl.uberModule()


def onBuild():

	with nk.Tab('Code'):

		nk.PyScript_Knob( 'eval' )

		nk.Sep()

		nk.Int_Knob( 'h4' , value =  10 )

		# nk.PyCustom_Knob('editor', '', f'sys.modules["{__name__}"].PythonEditor( nuke.thisNode() )' , flags='STARTLINE' )

		nk.PyCustom_Knob('editor', '', f'nk.umod.PythonEditor( nuke.thisNode() )' , flags='STARTLINE' )

		nk.String_Knob('code', '' , '' )

		nk.PyScript_Knob( 'test' )
			

'callbacks'

def onUserCreate():

	node = nuke.thisNode()

	if nuke.thisClass() == 'Group':

		nuke.createNode( 'Input' , 'name flow' )

		nuke.createNode( 'Output' )

		nk.hide_user_tab( node )


def onCreate():

	print( '11111')

	node = nuke.thisNode()

	print( __mod__.CONS )

	__mod__.CONS += 1


	# node.knob('User').setFlag( nuke.INVISIBLE )


def knobChanged():
	pass
	print( 'knobChanged' , nuke.thisKnob().name() , nuke.thisKnob().value() )


# def test():

# 	k = nuke.thisNode()['editor']

# 	print( k , k.value() )


def eval():

	# print( __mod__.CONS )

	# CONS += 100

	node = nuke.thisNode()

	widget = node.knobs()['editor'].getObject() # Obtenemos el widget real del PyCustom
	
	code = widget.toPlainText()

	# print( 222 , repr(code) )

	try:
		exec(code, {'nuke': nuke, '__name__': '__main__'})
	
	except Exception as e:
		nuke.message(str(e))



class PythonEditor(  mdl.UberClass  , QtWidgets.QPlainTextEdit  ):

	def __init__(self, node , parent=None):

		super().__init__(parent)

		self.node = node

		self.highlighter = PythonHighlighter(self.document())
		self.setMinimumHeight(180)
		self.setFont(QtGui.QFont("Consolas", 10))
		self.setStyleSheet("background-color: #1e1e1e; color: #d4d4d4;")


		fm = QtGui.QFontMetrics(self.font())
		self.setTabStopDistance(4 * fm.horizontalAdvance(" "))


		# code = self.node['code'].value()

		# self.setPlainText( code )

		# self.updateValue()

		self.textChanged.connect(self._on_text_changed)


	def _on_text_changed(self):

		# print( 67567 )

		self.node.knobs()['code'].setValue(self.toPlainText())


	def makeUI(self):

		return self


	def updateValue(self):

		code = self.node.knobs()['code'].value()
		if code != self.toPlainText():
			self.blockSignals(True)          # evita bucle
			self.setPlainText(code)
			self.blockSignals(False)


	def keyPressEvent(self, event):

		if event.key() == QtCore.Qt.Key.Key_Tab and not event.modifiers():
			self.insertPlainText("\t")
			return

		elif event.key() in (QtCore.Qt.Key.Key_Return, QtCore.Qt.Key.Key_Enter):

			cursor = self.textCursor()

			# Texto de la línea actual
			line_text = cursor.block().text()

			# Obtener tabs/espacios iniciales
			indent = ""
			for char in line_text:
				if char in (" ", "\t"):
					indent += char
				else:
					break

			if line_text.rstrip().endswith(":"):
				indent += "\t"

			self.insertPlainText("\n" + indent)
			return

		super().keyPressEvent(event)

