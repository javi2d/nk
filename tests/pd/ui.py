


import logging
log = logging.getLogger(__name__)



import nk
import mdl
import time

from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel

import nuke
from PySide6 import QtWidgets, QtCore, QtGui


from nukescripts.pythonhighlighter import PythonHighlighter
from PySide6 import QtCore, QtGui, QtWidgets  # o PySide6 en Nuke 16+


import inspect
import types

_nombre = 'Javi'

@property
def nombre(self):
	return self._nombre


@nombre.setter
def nombre(self, name):

	print( 'NombreCambiado')

	self._nombre = name


__mod__ = mdl.uberModule()


class UberClass:

	def __getattribute__( self , att ):

		cls = type(self)

		uber_mod = inspect.getmodule( cls )

		'aqui se recarga la definicion de clase'
		uber_cls =  getattr( uber_mod , cls.__name__ ) 
		
		new_value = getattr( uber_cls , att , None ) 
		cur_value = getattr( cls , att , None )
		
		new_raw = uber_cls.__dict__.get(att)
		# cur_raw = cls.__dict__.get(att)

		if cur_value:
			
			if inspect.isfunction( new_value ):

				cur_value.__code__ = new_value.__code__
				cur_value.__defaults__ = new_value.__defaults__
				cur_value.__kwdefaults__ = new_value.__kwdefaults__

			elif isinstance( new_value, property ):
				setattr( cls, att, new_value)

			elif isinstance( new_raw, classmethod ):
				setattr( cls, att, new_raw )

			elif isinstance( new_value, staticmethod ):
				setattr( cls, att, new_value )

			elif inspect.ismethoddescriptor( new_value ):
				pass

			elif inspect.isbuiltin(new_value):
				pass

			else:

				log.debug( f' UberClass -> Uncatch Type : {att} : {type( new_value )}')

		elif new_value:

			setattr( cls , att , new_value  )

		return super().__getattribute__(att)











class SimplePythonEditor(  mdl.UberClass  , QtWidgets.QPlainTextEdit  ):


	testSignal = QtCore.Signal(str)


	def updateValue(self):

		# necesario para que Nuke no se queje

		self.varfun()

		# self.closure()

		# print( self.texto )

		# self.metodoclase()

		# self.metodoestatico()


		self.testSignal.emit("hola232323")


	def varfun( self , fff = 100 ):

		print('varfun ok 333433')


	def closure( self ):

		def fun():
			print( 'closure ok' )

		return fun()


	@property
	def texto(self):
		return 'property ok22'

	@classmethod
	def metodoclase(cls):
		print("classmethod ok erreer")

	@staticmethod
	def metodoestatico():
		print("staticmethos ok eeee")




	def mi_slot(self):
		print("VERSION 2")





	# Faltan señales de QT





	def __init__(self, parent=None):

		super(SimplePythonEditor, self).__init__(parent)

		self.testSignal.connect(print)


		# self.btn = QtWidgets.QPushButton("Test", self)
		# self.btn.clicked.connect(self.mi_slot)


		self.highlighter = PythonHighlighter(self.document())
		self.setMinimumHeight(180)
		self.setFont(QtGui.QFont("Consolas", 10))
		self.setStyleSheet("background-color: #1e1e1e; color: #d4d4d4;")


		fm = QtGui.QFontMetrics(self.font())
		self.setTabStopDistance(4 * fm.horizontalAdvance(" "))


		self.textChanged.connect( self.updateValue )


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

	def makeUI(self):

		print(555)


		return self


	def updateValue(self):
		pass



	def setValue(self):

		print( 222)

	def value( self):

		print( 3333)






class PythonEditor(  mdl.UberClass  , QtWidgets.QPlainTextEdit  ):


	def __init__(self, parent=None):

		super().__init__(parent)

		self.testSignal.connect(print)


		# self.btn = QtWidgets.QPushButton("Test", self)
		# self.btn.clicked.connect(self.mi_slot)


		self.highlighter = PythonHighlighter(self.document())
		self.setMinimumHeight(180)
		self.setFont(QtGui.QFont("Consolas", 10))
		self.setStyleSheet("background-color: #1e1e1e; color: #d4d4d4;")


		fm = QtGui.QFontMetrics(self.font())
		self.setTabStopDistance(4 * fm.horizontalAdvance(" "))


		self.textChanged.connect( self.updateValue )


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

	def makeUI(self):

		print(555)


		return self


	def updateValue(self):
		pass



	def setValue(self):

		print( 222)

	def value( self):

		print( 3333)









class NukeFloatingWindow( mdl.UberClass , QtWidgets.QWidget  ):
	
	def __init__(self , parent = None ):

			
		super(NukeFloatingWindow, self).__init__(parent)

		self.initialize()


	def initialize( self ):

		# Configuramos el título y el tamaño de la ventana
		self.setWindowTitle("Ventana de Ejemplo con Botónssss en Nuke")
		self.resize(800, 150)
		
		# Layout principal vertical
		layout = QtWidgets.QVBoxLayout(self)
		
		# Etiqueta de texto
		self.label = QtWidgets.QLabel("Press The Button")
		layout.addWidget(self.label)
		
		# Botón interactivo
		self.btn = QtWidgets.QPushButton("¡Haz clic aquí!")
		layout.addWidget(self.btn)
		
		# Conectamos la señal 'clicked' del botón a una función personalizada
		self.btn.clicked.connect(self.on_button_clicked)

			
	def on_button_clicked(self):

		# Acción que se ejecuta al presionar el botón
		# self.label.setText("¡Botón prdfsdfssdfosssss!")
		print("El botssdsdsdsdasaqwwwwwwsssss.")

		self.initialize()







# Función para instanciar y mostrar la ventana asegurándonos de que 
# mantenga la referencia para evitar que Python la borre de la memoria (garbage collection).

def run():
	# Si ya existe una instancia previa, la cerramos para evitar duplicados
	global floating_win
	try:
		floating_win.close()
		floating_win.deleteLater()
	except:
		pass
		
	floating_win = PythonEditorWindow()
	floating_win.show()


class PythonHighlighter(QtGui.QSyntaxHighlighter):
	def __init__(self, document):
		super().__init__(document)
		self.highlighting_rules = []

		# Estilo para palabras clave (Azul negrita)
		keyword_format = QtGui.QTextCharFormat()
		keyword_format.setForeground(QtGui.QColor("#0000FF"))
		keyword_format.setFontWeight(QtGui.QFont.Bold)
		
		keywords = [
			'and', 'as', 'assert', 'break', 'class', 'continue', 'def',
			'del', 'elif', 'else', 'except', 'False', 'finally', 'for',
			'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'None',
			'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'True',
			'try', 'while', 'with', 'yield', 'self'
		]
		
		for word in keywords:
			pattern = QtCore.QRegularExpression(r'\b' + word + r'\b')
			self.highlighting_rules.append((pattern, keyword_format))

		# Estilo para cadenas de texto (Verde)
		string_format = QtGui.QTextCharFormat()
		string_format.setForeground(QtGui.QColor("#008000"))
		# Detecta cadenas entre comillas simples o dobles
		self.highlighting_rules.append((QtCore.QRegularExpression(r'".*?"|\'.*?\''), string_format))

		# Estilo para comentarios (Gris cursiva)
		comment_format = QtGui.QTextCharFormat()
		comment_format.setForeground(QtGui.QColor("#808080"))
		comment_format.setFontItalic(True)
		self.highlighting_rules.append((QtCore.QRegularExpression(r'#[^\n]*'), comment_format))

		# Estilo para números (Rojo oscuro)
		number_format = QtGui.QTextCharFormat()
		number_format.setForeground(QtGui.QColor("#800000"))
		self.highlighting_rules.append((QtCore.QRegularExpression(r'\b\d+\b'), number_format))

	def highlightBlock(self, text):
		# Aplica las reglas de resaltado a cada bloque de texto del editor
		for pattern, fmt in self.highlighting_rules:
			match_iterator = pattern.globalMatch(text)
			while match_iterator.hasNext():
				match = match_iterator.next()
				self.setFormat(match.capturedStart(), match.capturedLength(), fmt)


class PythonEditorWindow(QtWidgets.QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("Editor de Python con Resaltado de Sintaxis")
		self.resize(700, 500)

		# Widget central (Editor de texto plano)
		self.editor = QtWidgets.QPlainTextEdit(self)
		
		# Fuente monoespaciada ideal para código
		font = QtGui.QFont("Courier New", 11)
		self.editor.setFont(font)
		
		# Conectamos el resaltador de sintaxis al documento del editor
		self.highlighter = PythonHighlighter(self.editor.document())

		# Texto de prueba inicial
		codigo_inicial = (
			"# Ejemplo de código Python\n"
			"class MiClase:\n"
			"    def __init__(self, nombre):\n"
			"        self.nombre = nombre\n"
			"        print(f'Hola, {self.nombre}!')\n\n"
			"def sumar(a, b):\n"
			"    return a + b\n"
		)
		self.editor.setPlainText(codigo_inicial)

		# Botón para ejecutar el código escrito en el editor
		self.btn_ejecutar = QtWidgets.QPushButton("Ejecutar Código", self)
		self.btn_ejecutar.clicked.connect(self.ejecutar_codigo)

		# Layout principal
		layout = QtWidgets.QVBoxLayout()
		layout.addWidget(self.editor)
		layout.addWidget(self.btn_ejecutar)

		container = QtWidgets.QWidget()
		container.setLayout(layout)
		self.setCentralWidget(container)

	def ejecutar_codigo(self):
		codigo = self.editor.toPlainText()
		print("--- Ejecutando código del editor ---")
		try:
			exec(codigo)
		except Exception as e:
			print(f"Error de ejecución: {e}")





from PySide6 import QtWidgets, QtCore, QtGui

from nukescripts.pythonhighlighter import PythonHighlighter


from PySide6 import QtWidgets
import nuke

class MiKnobBasico( mdl.UberClass ,  QtWidgets.QPlainTextEdit ):
	def __init__(self, node=None):


		super().__init__(parent = None )

		self.node = nuke.thisNode()

		self.highlighter = PythonHighlighter(self.document())
		self.setPlaceholderText(u"Escribe tu c\u00f3digo Python aqu\u00ed...")
		
		font = QtGui.QFont("Consolas", 8)
		self.setFont(font)

	def keyPressEvent(self, event: QtGui.QKeyEvent):
		if event.key() == QtCore.Qt.Key_Tab and event.modifiers() == QtCore.Qt.NoModifier:
			self.insertPlainText("    ")
			event.accept()
		else:
			super().keyPressEvent(event)





	def makeUI(self):
		"""Método obligatorio. Nuke lo llama para obtener el widget."""
		return self

	def updateValue(self):
		"""Método que Nuke llama cuando necesita actualizar el valor del knob."""
		pass

	def on_click(self):
		print(f"Botón pulsado en el nododdddsdfsdf: {self.node.name()}")





class SimplePythonEditor(QtWidgets.QPlainTextEdit):
	def __init__(self, parent=None):
		super().__init__(parent)
		self.highlighter = PythonHighlighter(self.document())
		self.setPlaceholderText(u"Escribe tu c\u00f3digo Python aqu\u00ed...")
		
		font = QtGui.QFont("Courier New", 11)
		self.setFont(font)

	def keyPressEvent(self, event: QtGui.QKeyEvent):
		if event.key() == QtCore.Qt.Key_Tab and event.modifiers() == QtCore.Qt.NoModifier:
			self.insertPlainText("    ")
			event.accept()
		else:
			super().keyPressEvent(event)


	 


class PythonEditorCustomKnob(nuke.PyCustom_Knob):
	# def __init__(self, name, label=""):
	# 	# Inicializamos el knob personalizado en Nuke
	# 	super().__init__(name, label)
		
	def makeUI(self):
		# Este método se ejecuta cuando Nuke dibuja el panel de propiedades del nodo
		self._widget = SimplePythonEditor()
		self._widget.setMinimumHeight(150) # Altura mínima para que sea cómodo de usar
		return self._widget

	# def set_value(self, text):
	# 	"""Método opcional para inyectar código de manera programática"""
	# 	if hasattr(self, '_widget'):
	# 		self._widget.setPlainText(text)

	# def get_value(self):
	# 	"""Método para extraer el código que el usuario haya escrito en el editor"""
	# 	if hasattr(self, '_widget'):
	# 		return self._widget.toPlainText()
	# 	return ""






