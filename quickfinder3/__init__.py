#-----------------------------------------------------------
#
# QGIS Quick Finder Plugin
# Copyright (C) 2013 Denis Rouzaud
#
#-----------------------------------------------------------

import sys

def classFactory(iface):
    # The generated Qt .ui files import resources_rc as a
    # top-level module. Register the plugin's resources_rc
    # module under that name before loading the plugin.
    from . import resources_rc
    sys.modules["resources_rc"] = resources_rc

    from .quickfinder_plugin import QuickFinder
    return QuickFinder(iface)
