# EML/eml.py
#
# Ehemals der Monolith - jetzt nur noch ein Alias. Die Sprache lebt
# genau einmal, hier im Paket (world_view + meaning + operators).
# alf_main und aeltere Anreden greifen unveraendert durch.

from .world_view import read_world
from .meaning import interpret
from .operators import apply
