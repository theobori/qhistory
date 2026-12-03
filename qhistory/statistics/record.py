"""statistics Quake 1 map module."""

import os
import json

from pathlib import Path
from typing import Set

from pydantic import BaseModel, NonNegativeInt, ValidationError
from loguru import logger

from qhistory.statistics.inputs_couters import InputsCounters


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
    inputs_counters: InputsCounters

    _demo_path: Path

    def __hash__(self) -> int:
        return hash(self.timestamp)


def records_from_directory(
    source_directory: Path,
    strict_model_validation: bool = True,
    verbose: bool = False,
) -> Set[Record]:
    """_summary_

    Args:
        source_directory (Path): _description_
        strict_model_validation (bool, optional): _description_. Defaults to True.
        verbose (bool, optional): _description_. Defaults to False.

    Raises:
        e: _description_

    Returns:
        Set[Record]: _description_
    """

    ans: Set[Record] = set()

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
                ans.add(record)

            if verbose:
                logger.info(f"Found {valid_json_objs_count} valid JSON objects.")

    return ans
