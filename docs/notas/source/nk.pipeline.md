

```python

'Auto'





'Loaders'

nk.pipeline.scan_plugins( root )

nk.pipeline.load_plugins( root )

nk.pipeline.load_nodes( root )










def show_dev_tools():

easy_template =

def easy_setup( mod_name ):


def reload():

def rebuild( *nodes ):

def clear_reload():

def add_favorite_dir( name , path , *args , **kwargs ):




def preset_dict_parse( data ):

def load_ocio_config( knob_config ):

def load_prefdefaults( config ):

def load_knobdefaults( config ):

@contextmanager
def active_user_class( ucls ):


@contextmanager
def active_panel( ucls ):

def thisPanel():

def thisPanelNode():

def register_user_panel( ucls , *args , **kwargs ):

def create_user_node( ucls , params = '' , inpanel = True , forceFloat = False ):











```