
#command

import nuke
import mdl
import nk



__mod__ = mdl.uberModule()




def invoke( route = 'MyTest' , shortcut = '' ):
	print(3443)





params = dict( 

	name = '', 
	shortcut = '',
)



def invoke( route = '' , shortcut = '' ):
	pass




blur_value = 200




if 1:


	def b1():


		node = nuke.thisNode()

		print( nuke.value('filename') )
		print( nuke.value('string') )





		# node.knob('filename').setValue('ssss')

		pass


	def double():
		return nuke.frame()


	def boolean():


		return False



	def filename():

		value = '/sfddsf/sd/hyhyh %s' % nuke.thisNode()['double'].value()



		return value



	def string(): pass

	def uv():


		# print( nuke.thisKnob().value() )


		return [10,3]


	def updateUI():

		pass



	def autolabel():
		return 'hello'