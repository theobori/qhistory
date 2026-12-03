# My opinionated Quake 1 history tool

[![build badge](https://github.com/theobori/qhistory/actions/workflows/build.yml/badge.svg)](https://github.com/theobori/qhistory/actions/workflows/build.yml)

[![built with nix](https://builtwithnix.org/badge.svg)](https://builtwithnix.org)

This GitHub repository is a [KISS](https://en.wikipedia.org/wiki/KISS_principle) project that contains a CLI wrote in the Python language. The goal of this CLI is to build a static website that displays a history of my Quake 1 games, each linked to a Quake demo file.

## How it works

The tool uses statistics generated in JSON files by my fork of [vkQuake](https://github.com/Novum/vkQuake), called [my-vkQuake](https://github.com/theobori/my-vkquake). The HTML table is powered by [Tabulator](https://www.tabulator.info/) version 6.6.1.

## Command line interface

Below is the help message for the command-line tool.

```text
usage: qhistory [-h] -s SOURCE_DIRECTORY -d DESTINATION_DIRECTORY [--strict-model-validation | --no-strict-model-validation] [-t TITLE]
                [--site-url SITE_URL] [--html-secondary-color HTML_SECONDARY_COLOR] [-v | --verbose | --no-verbose]

options:
  -h, --help            show this help message and exit
  -s, --source-directory SOURCE_DIRECTORY
  -d, --destination-directory DESTINATION_DIRECTORY
  --strict-model-validation, --no-strict-model-validation
  -t, --title TITLE
  --site-url SITE_URL
  --html-secondary-color HTML_SECONDARY_COLOR
  -v, --verbose, --no-verbose
```

### Example

Below is a minimal template showing how to use the tool.

```bash
qhistory \
    --source-directory <vkquake-statistics-dir> \
    --destination-directory <destination-dir> \
    --site-url <site-url> \
    --verbose
```

## Contribute

If you'd like to contribute to the project, please follow the instructions provided in the [CONTRIBUTING.md](./CONTRIBUTING.md) file.
