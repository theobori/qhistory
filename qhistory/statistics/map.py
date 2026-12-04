"""qhistory statistics maps"""

import os
from pathlib import Path
from typing import Set

from pydantic import BaseModel
from qhistory.statistics.record import Records

MAPS_TXT_FILENAME = "maps.txt"


class Map(BaseModel):
    gamename: str
    mapname: str

    def __hash__(self):
        return hash(self.gamename + "#" + self.mapname)


type Maps = Set[Map]


def maps_from_directory(source_directory: Path) -> Maps:
    """_summary_

    Args:
        source_directory (Path): _description_

    Returns:
        Maps: _description_
    """

    maps: Maps = set()

    files_depth_one = os.listdir(source_directory)

    for file_depth_one in files_depth_one:
        path = Path(source_directory, file_depth_one)
        if not path.is_dir():
            continue

        maps_txt_path = path / MAPS_TXT_FILENAME
        if not maps_txt_path.exists():
            continue

        with open(maps_txt_path, "r") as f:
            lines = f.read().splitlines()

        for line in lines:
            line_stripped = line.strip()
            if len(line_stripped) == 0 or line == "start":
                continue

            _map = Map(gamename=file_depth_one, mapname=line)
            maps.add(_map)

    return maps


def get_unfinished_maps(records: Records, maps: Maps) -> Maps:
    """_summary_

    Args:
        records (Records): _description_
        maps (Maps): _description_

    Returns:
        Maps: _description_
    """

    finished_maps: Maps = set()

    for record in records:
        finished_map = Map(gamename=record.gamename, mapname=record.mapname)
        finished_maps.add(finished_map)

    unfinished_maps = maps ^ finished_maps

    return unfinished_maps
