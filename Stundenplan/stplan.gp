##############################################################################
#
#  PROJEKT:   Stundenplan 1.0 fuer FreeGEOS
#  DATEI:     stplan.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     stplan.app
longname "Stundenplan"

# Kennung STPL mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "STPL"
tokenid    16506

type   appl, process, single
class  SProcessClass
appobj SApp

heapspace 6000
stack     5000

library geos
library ui
library ansic
library spool

resource AppResource  ui-object
resource Interface    ui-object
resource MenuUI       ui-object
resource DialogUI     ui-object
resource PrintUI      ui-object
# Die Dokumentgruppe laeuft im Prozess-Thread
resource DocGroupUI   object
resource ICONRESOURCE lmem read-only shared
resource StringsUI    lmem read-only shared
resource DataCode     code read-only shared
resource DrawCode     code read-only shared
resource PageCode     code read-only shared
resource PrintCode    code read-only shared
resource LogicCode    code read-only shared
resource DialogCode   code read-only shared
