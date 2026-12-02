"""qhistory cli module"""

import os
import sys
import shutil

from argparse import ArgumentParser, BooleanOptionalAction
from pathlib import Path

from loguru import logger

from qhistory.statistics import records_from_directory
from qhistory.web import homepage_html_render, favicon_base64_write, font_base64_write


def cli_create_parser() -> ArgumentParser:
    """_summary_

    Returns:
        ArgumentParser: _description_
    """
    parser = ArgumentParser()

    parser.add_argument(
        "-s",
        "--source-directory",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "-d",
        "--destination-directory",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--strict-model-validation",
        action=BooleanOptionalAction,
    )

    parser.add_argument(
        "-t",
        "--web-page-title",
        required=False,
        type=str,
        default="qhistory",
    )

    return parser


def _cli_qhistory() -> None:
    """_summary_"""
    parser = cli_create_parser()
    namespace = parser.parse_args()

    records = records_from_directory(
        namespace.source_directory, namespace.strict_model_validation
    )

    # not creating a temporary directory by choice.
    os.makedirs(namespace.destination_directory, exist_ok=True)
    for record in records:
        shutil.copyfile(
            record._demo_path, namespace.destination_directory / record.demoname
        )

    filtered_records = [
        record
        for record in records
        if record.is_automatically_produced and record.is_completed
    ]
    homepage_html = homepage_html_render(namespace.web_page_title, filtered_records)
    with open(namespace.destination_directory / "index.html", "w") as f:
        f.write(homepage_html)

    favicon_base64_write(namespace.destination_directory / "favicon.ico")
    font_base64_write(namespace.destination_directory / "q1.ttf")


def cli_qhistory() -> None:
    """Main project script."""

    try:
        _cli_qhistory()
    except Exception as e:
        logger.exception(e)
        sys.exit(1)
