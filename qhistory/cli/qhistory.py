"""qhistory cli module"""

import os
import sys
import shutil

from argparse import ArgumentParser, BooleanOptionalAction
from pathlib import Path

from loguru import logger

from qhistory.statistics import (
    records_from_directory,
    get_unfinished_maps,
    maps_from_directory,
)
from qhistory.web import (
    homepage_html_render,
    favicon_base64_write,
    font_base64_write,
    rss_create,
)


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
        "--title",
        required=False,
        type=str,
        default="qhistory",
    )
    parser.add_argument(
        "--site-url",
        required=False,
        type=str,
        default="http://localhost",
    )
    parser.add_argument(
        "--html-secondary-color",
        required=False,
        type=str,
        default="red",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action=BooleanOptionalAction,
    )

    return parser


def _cli_qhistory() -> None:
    """_summary_"""
    parser = cli_create_parser()
    namespace = parser.parse_args()

    logger.info("Fetching the statistics records.")
    records = records_from_directory(
        namespace.source_directory, namespace.strict_model_validation, namespace.verbose
    )

    logger.info(f"Filtering the fetched statistics records.")
    filtered_records = [
        record
        for record in records
        if record.is_automatically_produced and record.is_completed
    ]

    filtered_records.sort(key=lambda r: r.timestamp, reverse=True)

    logger.info("Fetching maps for every game.")
    maps = maps_from_directory(namespace.source_directory)
    unfinished_maps = get_unfinished_maps(filtered_records, maps)

    logger.info("Copying the demo files.")
    for record in filtered_records:
        demo_source_path = record._demo_path
        demo_destination_path = namespace.destination_directory / record.demoname

        if namespace.verbose:
            logger.info(
                f"Copying file from '{demo_source_path}' to '{demo_destination_path}'."
            )

        shutil.copyfile(demo_source_path, demo_destination_path)

    # not creating a temporary directory by choice.
    logger.info(f"Creating the directory '{namespace.destination_directory}'.")
    os.makedirs(namespace.destination_directory, exist_ok=True)

    logger.info(f"Rendering the homepage template.")
    homepage_html = homepage_html_render(
        namespace.title,
        filtered_records,
        unfinished_maps,
        namespace.html_secondary_color,
    )
    homepage_path = namespace.destination_directory / "index.html"
    logger.info(f"Writing the homepage to '{homepage_path}'.")
    with open(homepage_path, "w") as f:
        f.write(homepage_html)

    favicon_path = namespace.destination_directory / "favicon.ico"
    logger.info(f"Writing the favicon to '{favicon_path}'.")
    favicon_base64_write(favicon_path)

    font_path = namespace.destination_directory / "q1.ttf"
    logger.info(f"Writing the Quake 1 font to '{font_path}'.")
    font_base64_write(font_path)

    logger.info(f"Creating the RSS feed.")
    rss = rss_create(filtered_records, namespace.title, namespace.site_url)
    rss_path = namespace.destination_directory / "rss.xml"
    logger.info(f"Writing the RSS feed to '{rss_path}'.")
    with open(rss_path, "w") as f:
        f.write(rss)


def cli_qhistory() -> None:
    """Main project script."""

    try:
        _cli_qhistory()
    except Exception as e:
        logger.exception(e)
        sys.exit(1)
