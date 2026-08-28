# Quick Finder – Portierungsnotizen (QGIS 2.x → QGIS 3.34+)

Dieser Ordner ist die geportete Version von
https://github.com/3nids/quickfinder (Stand: `master`-Branch, archiviert).

## Ausgangslage

Der `master`-Branch des Original-Repos war bereits teilweise auf PyQt5/
Python 3 vorbereitet (`qgisMinimumVersion=2.99`), aber nicht lauffähig
auf aktuellen QGIS-3-Versionen, weil noch mehrere QGIS-2- und
Python-2-Altlasten enthalten waren.

## Was wurde geändert

**Python 2 → Python 3**
- `unicode(...)` → `str(...)` (project_finder.py, project_search_model.py)
- `dict.has_key(x)` → `x in dict` (project_finder.py, configuration_dialog.py)
- `dict.values()[i]` → `list(dict.values())[i]` (project_search_model.py,
  Python-3-`dict.values()` ist eine View, nicht indizierbar)
- toter Python-2-Zweig in `http_finder.py` (nutzte nicht importiertes
  `urllib.urlencode`) repariert, falls er je erreicht wird
- Integer-Division `x/3` (ergibt in Python 3 einen `float`, aber
  `QSpinBox.setValue()` erwartet `int`) → `x//3` (refresh_dialog.py)

**QGIS 2 → QGIS 3 API**
- `QgsMapLayerRegistry.instance()` (entfernt) → `QgsProject.instance()`
  (project_finder.py, project_search.py)
- `QgsMessageBar.WARNING` / `QgsMessageBar.MessageLevel` (entfernt) →
  `Qgis.Warning` / `Qgis.MessageLevel` (abstract_finder.py, http_finder.py,
  project_finder.py, quickfinder_plugin.py)
- `QgsGenericProjectionSelector` (entfernt) → `QgsProjectionSelectionDialog`,
  inkl. angepasster API (`setCrs()`/`crs()` statt
  `setSelectedAuthId()`/`selectedAuthId()`) (configuration_dialog.py)
- `mapCanvas.mapRenderer()` (entfernt) → `mapCanvas.mapSettings()`
  (finder_box.py)
- `QgsCoordinateTransform(src, dst)` → `QgsCoordinateTransform(src, dst,
  QgsProject.instance().transformContext())`, seit QGIS 3 erforderlich
  (finder_box.py)
- `QgsGeometry.exportToWkt()` (veraltet) → `asWkt()` (project_finder.py)
- `QFileDialog.getSaveFileName()`/`getOpenFileName()` geben in PyQt5 ein
  Tupel `(pfad, filter)` zurück statt nur eines Strings wie in PyQt4 –
  Aufrufe entsprechend angepasst (configuration_dialog.py)

**Zukunftssicherheit (Qt5 → Qt6, z.B. neuere QGIS-Builds)**
- `.exec_()` → `.exec()` (in PyQt6 heißt die Methode nur noch `exec()`)
- `Qt.BackgroundColorRole` → `Qt.BackgroundRole` (veralteter Alias)

## Was NICHT verändert wurde: `qgissettingmanager`

Das Original-Plugin bindet `qgissettingmanager` als Git-Submodul ein.
Beim ZIP-Download von GitHub werden Submodule nicht mitgeliefert, daher
fehlt der Ordner hier. Das ist aber unproblematisch: Die Bibliothek
wird aktiv unter https://github.com/opengisch/qgissettingmanager
gepflegt und ist bereits vollständig für QGIS 3 gebaut (Mindestversion
QGIS 3.2). Ihre API (`add_setting`, `Scope.Global`/`Scope.Project`,
`Bool`/`String`/`Integer`, `self.settings.value()`, `SettingDialog`)
passt exakt zu dem, was `core/my_settings.py` und
`gui/configuration_dialog.py` aufrufen – hier ist keine Anpassung nötig.

**Vor dem ersten Start unbedingt nachholen:**

```bash
cd quickfinder   # dieser Plugin-Ordner
git clone https://github.com/opengisch/qgissettingmanager.git
```

(Falls das Plugin-Verzeichnis selbst kein Git-Repo ist, einfach den
ZIP-Inhalt von https://github.com/opengisch/qgissettingmanager
herunterladen und als Ordner `qgissettingmanager` hier ablegen.)

## Build-Schritte

Die `.ui`-Dateien und `resources.qrc` müssen noch kompiliert werden
(nicht Teil des Python-Quellcodes, daher hier nicht automatisch
erzeugt):

```bash
cd quickfinder
pyuic5 --from-imports -o ui/ui_configuration.py ui/ui_configuration.ui
pyuic5 --from-imports -o ui/ui_projectsearch.py ui/ui_projectsearch.ui
pyuic5 --from-imports -o ui/ui_refresh.py ui/ui_refresh.ui
pyrcc5 -o resources_rc.py resources.qrc
```

(Das mitgelieferte `Makefile` macht das automatisch über `make compile`,
sofern `qgis.PyQt.uic.pyuic`/`pyrcc5` verfügbar sind – am einfachsten
in der QGIS-Python-Umgebung selbst ausführen.)

Danach den ganzen Ordner nach
`~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/quickfinder`
(Linux) bzw. den entsprechenden Plugin-Ordner unter Windows/macOS
kopieren und in QGIS über den Plugin-Manager aktivieren.

## Ungetestet / worauf noch zu achten ist

Ich konnte diese Portierung **nicht in einer echten QGIS-3.34-Umgebung
laufen lassen** (kein QGIS in dieser Sandbox verfügbar) – nur auf
Python-3-Syntax und bekannte QGIS-2→3-API-Änderungen geprüft. Bitte vor
produktivem Einsatz kurz durchklicken:

- GeoMapFish- und OSM/Nominatim-Suche (Netzwerk-Antwortformate können
  sich seit 2018 geändert haben, unabhängig vom QGIS-Port)
- Projekt-Suche (SQLite-Index) inkl. Anlegen/Bearbeiten/Aktualisieren
  von Suchen
- CRS-Auswahl-Dialog für GeoMapFish (`QgsProjectionSelectionDialog`)
- `crs.postgisSrid()` – existiert weiterhin in QGIS 3, gilt aber als
  älterer Teil der API; falls Warnungen auftauchen, ggf. auf
  `crs.postgisSrid()`-Alternative über `QgsCoordinateReferenceSystem`
  prüfen
