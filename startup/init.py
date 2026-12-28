

import logging
log = logging.getLogger(__name__)

log.info( ' >> init stage' )

import nk
nk.startup.consume( nk.startup.INIT_CHAIN )