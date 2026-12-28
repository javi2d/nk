







La idea general es compactar todo un pipeline dentro de un módulo, para ello se provee de otros dos modulos:

mdl Que nos da una serie de utilidades generalde de python

nk Que simplifica la gestion y el desarrollo de los elementos que definiran el pipeline









La aplicaicon consta de dos módulos

## mdl

Es un modulo de utilidades que no depende de nuke.
	
	Contiene los siguientes módulos

	mdl.clock Utilidades relativas a tiempo y fechas
	mdl.debug Utilidades para facilitar el debug del código
	mdl.mp Utilidades para multiproceso
	mdl.shell Utilidades de manejo de paths
	mdl.uber Utilidades para recarga de código

## nk

Es un modulo dependiente de nuke ( y de mdl ) que nos permite gestionar los elementos que definen un pipeline, callbacks, plugins, modulos etc de una manera compacta y sencilla. Además permite agilizar el desarrollo mediante las herramientas que le brinda el modulo mdl.

	Contiene los siguientes modulos:

	mdl.build
	mdl.nscript
	mdl.proto

	Motor de unodes


	mdl.callback Gestion y definicion de callbacks

	mdl.cmd Gestion y deinicion de comendos en menus

	mdl.history Utilidades para gestionar los historicos de los scripts

	mdl.label Generador de labels para los nodos

	mdl.localize Localize alternativo

	mdl.node Utilidaes de nodos

	mdl.ocio Utilidades de gestion de nombres de espacios de color

	mdl.read Utiliades de carga de readers

	mdl.render Utilidades de render ( bg y fg )

	mdl.script Utilidades de script ( .nk )

	mdl.sync Utilidades de copia

	mdl.taskbar Generador de taskbars
