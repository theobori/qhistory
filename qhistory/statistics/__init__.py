"""This module is a helper to manage the Quake 1 data produced by vkQuake fork."""

from qhistory.statistics.record import records_from_directory, Records
from qhistory.statistics.map import Maps, get_unfinished_maps, maps_from_directory

__all__ = [
    "records_from_directory",
    "Maps",
    "Records",
    "get_unfinished_maps",
    "maps_from_directory",
]
