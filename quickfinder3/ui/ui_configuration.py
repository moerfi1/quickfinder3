"""
Loads the Configuration dialog form directly from the .ui file at runtime
(via qgis.PyQt.uic), instead of relying on a pre-compiled pyuic5 module.
This avoids needing to run pyuic5 as a build step.
"""
import os

from qgis.PyQt import uic

_UI_PATH = os.path.join(os.path.dirname(__file__), 'ui_configuration.ui')

Ui_Configuration, _QtBaseClass = uic.loadUiType(_UI_PATH)
