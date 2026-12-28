


import logging
log = logging.getLogger(__name__)

log.info( ' >> menu stage' )

import nk
nk.startup.consume( nk.startup.MENU_CHAIN )


