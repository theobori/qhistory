"""statistics Quake 1 map module."""

import os
import json

from pathlib import Path
from typing import List

from pydantic import BaseModel, NonNegativeInt, ValidationError
from loguru import logger

from qhistory.statistics.inputs_couters import InputsCounters

type Records = List[Record]


class Record(BaseModel):
    """This model represents Quake 1 data produced by my vkQuake fork."""

    killed_monsters: NonNegativeInt
    total_monsters: NonNegativeInt
    found_secrets: NonNegativeInt
    total_secrets: NonNegativeInt
    mapname: str
    levelname: str
    gamename: str
    map_time: float
    current_skill: NonNegativeInt
    demoname: str
    timestamp: NonNegativeInt
    engine_name_and_ver: str
    statistics_ver: str
    is_completed: bool
    is_automatically_produced: bool
    deaths: NonNegativeInt
    is_shotgun_start: bool
    inputs_counters: InputsCounters

    _demo_path: Path

    def __hash__(self) -> int:
        return hash(self.timestamp)

    def xml(self) -> str:
        """Returns a XML representation of the model.

        Returns:
            str: The XML representation.
        """

        lines = []

        lines.append("<record>")
        lines.append(f"  <killed_monsters>{self.killed_monsters}</killed_monsters>")
        lines.append(f"  <total_monsters>{self.total_monsters}</total_monsters>")
        lines.append(f"  <found_secrets>{self.found_secrets}</found_secrets>")
        lines.append(f"  <total_secrets>{self.total_secrets}</total_secrets>")
        lines.append(f"  <mapname>{self.mapname}</mapname>")
        lines.append(f"  <levelname>{self.levelname}</levelname>")
        lines.append(f"  <gamename>{self.gamename}</gamename>")
        lines.append(f"  <map_time>{self.map_time}</map_time>")
        lines.append(f"  <current_skill>{self.current_skill}</current_skill>")
        lines.append(f"  <demoname>{self.demoname}</demoname>")
        lines.append(f"  <timestamp>{self.timestamp}</timestamp>")
        lines.append(
            f"  <engine_name_and_ver>{self.engine_name_and_ver}</engine_name_and_ver>"
        )
        lines.append(f"  <statistics_ver>{self.statistics_ver}</statistics_ver>")
        lines.append(f"  <is_completed>{self.is_completed}</is_completed>")
        lines.append(
            f"  <is_automatically_produced>{self.is_automatically_produced}</is_automatically_produced>"
        )
        lines.append(f"  <deaths>{self.deaths}</deaths>")
        lines.append(f"  <is_shotgun_start>{self.is_shotgun_start}</is_shotgun_start>")
        lines.append(
            f"  <inputs_counters_jump>{self.inputs_counters.jump}</inputs_counters_jump>"
        )
        lines.append(
            f"  <inputs_counters_forward>{self.inputs_counters.forward}</inputs_counters_forward>"
        )
        lines.append(
            f"  <inputs_counters_moveleft>{self.inputs_counters.moveleft}</inputs_counters_moveleft>"
        )
        lines.append(
            f"  <inputs_counters_moveright>{self.inputs_counters.moveright}</inputs_counters_moveright>"
        )
        lines.append(
            f"  <inputs_counters_back>{self.inputs_counters.back}</inputs_counters_back>"
        )
        lines.append(
            f"  <inputs_counters_attack>{self.inputs_counters.attack}</inputs_counters_attack>"
        )
        lines.append("</record>")

        ans = "\n".join(lines)

        return ans


def records_from_directory(
    source_directory: Path,
    strict_model_validation: bool = True,
    verbose: bool = False,
) -> Records:
    """_summary_

    Args:
        source_directory (Path): _description_
        strict_model_validation (bool, optional): _description_. Defaults to True.
        verbose (bool, optional): _description_. Defaults to False.

    Raises:
        e: _description_

    Returns:
        Records: _description_
    """

    records: Records = []

    for root, _, files in os.walk(source_directory):
        for filename in files:
            if not filename.startswith("statistics_") or not filename.endswith(".json"):
                continue

            filepath = Path(root, filename)

            if verbose:
                logger.info(f"Fetching records from the file '{filepath}'.")

            with open(filepath, "r") as f:
                lst = json.load(f)

            valid_json_objs_count = 0

            for obj in lst:
                record: Record
                try:
                    record = Record.model_validate(obj)
                except ValidationError as e:
                    if strict_model_validation:
                        raise e
                    else:
                        if verbose:
                            logger.warning(e)

                    continue

                record._demo_path = Path(root, record.demoname)

                valid_json_objs_count += 1
                records.append(record)

            if verbose:
                logger.info(f"Found {valid_json_objs_count} valid JSON objects.")

    return records
