"""
Resolves plugin icon files from disk.

The original plugin loaded icons through the Qt Resource System
(":/plugins/quickfinder/icons/...") which requires a resources_rc.py
compiled from resources.qrc via pyrcc5. To avoid that extra build step,
icons are loaded directly from the icons/ folder shipped with the plugin.
"""
import os

_PLUGIN_DIR = os.path.dirname(os.path.abspath(__file__))
ICONS_DIR = os.path.join(_PLUGIN_DIR, 'icons')


def icon_path(name):
    """Return the absolute filesystem path to an icon shipped with the plugin."""
    return os.path.join(ICONS_DIR, name)
