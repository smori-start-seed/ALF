# EML/config.py
#
# Schwellen der Bedeutung - gesammelt statt im Code vergraben.
# Die Sprache urteilt, aber die Grenzen stehen hier offen.
# (Paket-eigene Config; deshalb from .config import *)

# ------------------------------------------------------------
#  SPHERE - Harmonie-Urteile
# ------------------------------------------------------------

SPHERE_STABIL_AB = 0.6     # harmonie darueber: stabil
SPHERE_FRAGIL_AB = 0.3     # darueber bis stabil: fragil, darunter: chaos

# ------------------------------------------------------------
#  DRIFT / META / ENERGIE
# ------------------------------------------------------------

DRIFT_HOCH_AB = 0.4        # drift darueber: die Welt wandert

META_STABIL_AB = 0.6       # meta darueber: stabil
META_CHAOS_UNTER = 0.3     # meta darunter: chaos

ENERGIE_LOW_UNTER = 0.3    # energie darunter: hungrig
ENERGIE_REICH_AB = 0.7     # energie darueber: gesaettigt

# ------------------------------------------------------------
#  DAS INNERE GERICHT
# ------------------------------------------------------------

EML_SCHATTEN = True        # Wirk-Woerter laufen erst durch den Schattenlauf (Grundsatz 2)
