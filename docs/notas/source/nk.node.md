```python

def filename( node ,  proxy_mode = None , replace = False ):


def file_knobs( node ):


def readers_in_error( recursive = True ):


def is_reader( node ):


def all_readers( recursive = False ):

def swap_paths( node ):

def next_node_version( node ):

def prev_node_version( node ):


def set_node_version( node , version ):

def frames( node ):

def write_knobs( node = None ):

def reload( node ):

IN_FOCUS = []

def set_focus( kname  , always = False ):

def copy_location( source , target , xoffset = 0 , yoffset = 0  ):


def deps( node ):

def viewer_deps():

def select_dependent( nodes = None ):

def select_connected():

def get_connected():

def select_same_color():

def select_same_class():

def select_same_label():

@contextmanager
def unselection():

def clear_selection():

def set_selected( nodes ):

def select_in_error( recursive = False ):

def get_in_error( recursive = False ):



```