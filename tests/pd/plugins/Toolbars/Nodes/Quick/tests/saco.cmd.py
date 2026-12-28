# -*- coding: utf-8 -*-

import nuke
import mdl
import nk

import nukescripts

import re

import io

from PySide6 import  QtWidgets, QtGui, QtCore
from nukescripts.pythonhighlighter import PythonHighlighter

import __main__


__mod__ = mdl.uberModule()

class Node:

	def build():

		'knobs'

		with nk.Tab('NoOp'):

			nk.PyScript_Knob( 'eval' )

			nk.Sep()

			nk.PyCustom_Knob('editor', '', f'sys.modules["{__name__}"].PythonEditor( nuke.thisNode() )' , flags='STARTLINE' )

			nk.String_Knob('code', '' , '' )

			nk.PyScript_Knob( 'test' )

	
	'callbacks'

	def onUserCreate():

		node = nuke.thisNode()

		nuke.createNode( 'Input' , 'name flow' )

		nuke.createNode( 'Output' )

		nk.hide_user_tab( node )


	def onCreate():

		node = nuke.thisNode()

		


		# node.knob('User').setFlag( nuke.INVISIBLE )


	def knobChanged():
		pass
		# print( 'knobChanged' )


	def test():

		k = nuke.thisNode()['editor']

		print( k , k.value() )


	def eval():

		# print( __mod__.CONS )

		# CONS += 100

		node = nuke.thisNode()

		widget = node['editor'].getObject() # Obtenemos el widget real del PyCustom
		
		code = widget.toPlainText()

		print(repr(code))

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

		self.node['code'].setValue(self.toPlainText())




	def makeUI(self):

		return self


	def updateValue(self):

		code = self.node['code'].value()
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

























	# print( repr( nk.node.active_node() ) )



	# return

	# for i in dir( __main__):

	# 	print( i )

	# print( __main__.gizmos )

	# # print( dir(__main__) )

	# #nk.nscript.hide_system_knobs( nuke.selectedNode() )













class SimplePythonEditor(QtWidgets.QPlainTextEdit):
	def __init__(self, parent=None):
		super().__init__(parent)
		# Aplicamos el resaltador de Python nativo de Nuke al documento
		self.highlighter = PythonHighlighter(self.document())
		
		# Opcional: Ajustar una fuente monoespaciada limpia
		self.setPlaceholderText("Escribe tu código Python aquí...")

		font = QtGui.QFont("Courier New", 11)
		self.setFont(font)

def _invoke():


	# Para probarlo como panel flotante dentro de Nuke:
	__mod__.editor = SimplePythonEditor()
	__mod__.editor.show()




















def _invoke():

	nk.cmd.compute_shortcuts()



	# n = nuke.selectedNode()

	# tabs = [ k for k in n.allKnobs() if isinstance( k , nuke.Tab_Knob) ]

	# [ k.setFlag(0x400) for k in tabs ]


	# n.addKnob( nuke.Tab_Knob( '' , '' ) )





def _invoke():

	nk.script.export_as_gizmo( nuke.selectedNode() )





def _invoke():

	with mdl.clock.timeit():

		h = nk.node.deps_hash( nuke.selectedNode() )

		print( h )




def _invoke():

	# script_path = nk.script.script_path()

	# history = script_path.parent()( nk.history.HISTORY_PATH )
	
	


	menu = QtWidgets.QMenu()

	menu.addAction("Crear Blur", lambda: nuke.createNode("Blur"))
	menu.addAction("Crear Grade", lambda: nuke.createNode("Grade"))

	menu.addSeparator()

	menu.addAction("Hola", lambda: print("Hola"))

	# mostrar bajo el cursor
	menu.exec_(QtGui.QCursor.pos())








def _invoke():

	nk.node.relink()




def _invoke():

	for g in nuke.selectedNodes():

		with g:

			[ nuke.delete(n) for n in g.nodes() ]

			nuke.nodePaste('%clipboard%')







def _invoke():

	nk.callback.get_defined_callbacks()
	





def _invoke():

	c = nuke.selectedNode()['publish'].command()

	print( c )



def _invoke():


	nk.history.export_dependencies( nk.HOME('test.nk') , nuke.selectedNode() )	




def _invoke():

		
	script_path = nk.script.script_path()

	history = script_path.parent()( nk.history.HISTORY_PATH )
	
	


	menu = QtWidgets.QMenu()

	menu.addAction("Crear Blur", lambda: nuke.createNode("Blur"))
	menu.addAction("Crear Grade", lambda: nuke.createNode("Grade"))

	menu.addSeparator()

	menu.addAction("Hola", lambda: print("Hola"))

	# mostrar bajo el cursor
	menu.exec_(QtGui.QCursor.pos())



def _invoke():

	with nuke.activeGroup():

		print( repr( nuke.thisGroup() ) )

		print( repr( nuke.selectedNode() ) )





def _invoke():

	task = mdl.data.Database( './.resources/test.db' )

	# task.clear()

	with task.write() as data:

		data.done  = 0
		data.total = 1000
		data.msg = 'msg'
		data.cancel = False


	print( task.read() )

	nk.task.start_worker( task )







	# print( db.read() )


	# with db.write() as data:

	# 	data['ssss'] = 100


	# print( db.read() )









def invoke_():

	file_path = mdl.shell('test.nk')

	"""
	Parses a Nuke .nk file and extracts a hierarchical tree of nodes and groups,
	displaying them as Node Type : Node Name with tabbed indentation for groups.
	"""
	try:
		with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
			content = f.read()
	except Exception as e:
		print(f"Error opening file: {e}")
		return

	lines = content.splitlines()
	
	# Stack to keep track of current group hierarchy
	# Each element will be an indentation level or group context
	indent_level = 0
	
	print(f"--- Nuke Script Structure: {file_path} ---\n")
	
	i = 0
	while i < len(lines):
		line = lines[i].strip()
		
		# Look for node definitions (e.g., Read { ... }, Group { ... }, Blur { ... })
		# A node declaration usually starts with a word followed by '{'
		node_match = re.match(r'^([A-Za-z0-9_]+)\s*\{', line)
		
		if node_match:
			node_type = node_match.group(1)
			node_name = "Unnamed"
			
			# Scan inside the node block to find its 'name' knob
			# We look ahead until the matching closing brace or end of block
			brace_count = 1
			j = i + 1
			while j < len(lines) and brace_count > 0:
				inner_line = lines[j].strip()
				if '{' in inner_line:
					brace_count += inner_line.count('{')
				if '}' in inner_line:
					brace_count -= inner_line.count('}')
					
				# Look for name knob: name NodeName
				name_match = re.match(r'^name\s+(.+)$', inner_line)
				if name_match:
					node_name = name_match.group(1).strip()
				j += 1
			
			# Print the formatted node line with indentation
			tabs = "\t" * indent_level
			print(f"{tabs}{node_type} : {node_name}")
			
			# If the node type is a Group (or similar container like LiveGroup, Gizmo),
			# increase the indentation level for its internal nodes
			if node_type in ['Group', 'LiveGroup', 'Gizmo']:
				indent_level += 1
				
		# Check for closing brace of a group
		elif line == 'end_group' and indent_level > 0:
			indent_level -= 1
			
		i += 1






















def _invoke():

	cbs = nk.callback.get_current_callbacks()

	for k,v in cbs.items():

		print( k, type(v) )





def _invoke():

	
	nones = []

	dicts = []

	lists = []

	other = []


	adders = [ att for att in dir(nuke) if att.startswith( 'add' ) ]

	for att in adders:

		att = att.replace( 'add' , '' , 1 )

		att = att[0].lower() + att[1:] + 's'

		if att in [ 'afterRecordings', 'afterReplays', 'beforeRecordings', 'beforeReplays' ]:

			att = '_' + att

		if att == 'defaultColorspaceMappers':

			cbs = nuke.defaultLUTMappers

		elif att == 'renderProgresss':

			cbs = nuke.renderProgresses 

		else:

			cbs = getattr( nuke.callbacks , att , None )



		if cbs == None:
			
			nones.append( att )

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
	print( nones )






def _invoke():

	nk.history.live_loader()

	# root_text = "Root {\n" + nuke.root().writeKnobs() + "\n}\n"
	# print(root_text)


	# buffer = io.StringIO()
	# nuke.scriptSave(buffer, nodes=[nuke.root()])
	# return buffer.getvalue()









if False:

	pass

	
# 	res = nuke.scriptSaveToTemp('test', True )

# 	with open('test', 'r', encoding='utf-8', errors='ignore') as f:
# 		script = f.read()
		

# 	match = re.search(r'^Root\s*\{', script, re.MULTILINE)
	
# 	if not match:
# 		return None

# 	start = match.start()
# 	brace_count = 0
# 	i = match.end() - 1  # nos posicionamos en la '{' de Root

# 	while i < len(script):
# 		char = script[i]
# 		if char == '{':
# 			brace_count += 1
# 		elif char == '}':
# 			brace_count -= 1
# 			if brace_count == 0:
# 				# Encontramos el cierre del Root
# 				return script[start:i+1]
# 		i += 1

# 	return None  # no se encontró cierre balanceado






# 	nkp.ps_window.run()

# 	pass


# 	# toolsets_path = mdl.shell( toolsets_path , delegated = 1 )


# 	n = nuke.selectedNode()

# 	tabs = [ k for k in n.allKnobs() if isinstance(k, nuke.Tab_Knob ) ][1:]

# 	path = tabs[0].tooltip().strip() if tabs else ''


# 	path = nuke.getFilename( 'Save Tool as..' , pattern = '*.nk' , default = path )

# 	if not path.endswith('.nk'): path += '.nk'

# 	path = mdl.shell( path )

# 	if tabs:

# 		tabs[0].setTooltip( path )


# 	nuke.createToolset( path.basename() , rootPath = path.parent() )

# 	nukescripts.toolsets.refreshToolsetsMenu()





# def invoke2():
	
# 	node = nuke.selectedNode()


# 	print( nk.node.deps_hash(node)  )














# def invoke2():

# 	for i in range( 100 ):

# 		nk.create_unode( 'NoOp.variant' )









# def invoke_serilize_root():

# 	node = nuke.root()

# 	root = node.writeKnobs( nuke.WRITE_ALL | nuke.TO_SCRIPT | nuke.TO_VALUE | nuke.WRITE_USER_KNOB_DEFS | nuke.WRITE_NON_DEFAULT_ONLY )

# 	root = 'Root {%s\n}\n' % root 

# 	if nuke.selectedNodes():

# 		nuke.nodeCopy('%clipboard%')
# 		clipboard = nk.pyside.QtGui.QGuiApplication.clipboard().text()

# 	else:

# 		clipboard = ''	


# 	path = mdl.shell( 'out.nk' )

# 	with path.w() as f:

# 		f.write( root + clipboard )


# 	print( root )
