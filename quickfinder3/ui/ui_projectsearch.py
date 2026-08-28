"""
Loads the ProjectSearch dialog form directly from the .ui file at runtime
(via qgis.PyQt.uic), instead of relying on a pre-compiled pyuic5 module.
This avoids needing to run pyuic5 as a build step.
"""
import os

from qgis.PyQt import uic
from .. import resources_rc

_UI_PATH = os.path.join(os.path.dirname(__file__), 'ui_projectsearch.ui')

Ui_ProjectSearch, _QtBaseClass = uic.loadUiType(_UI_PATH)
