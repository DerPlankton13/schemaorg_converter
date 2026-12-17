import argparse
import logging
from pathlib import Path

from schemaorg_converter.config import (
    ApiFetchingConfig,
    BiosamplesConfig,
    BiosamplesUpliftRecordConfig,
    FlatDataConfig,
    GenericUpliftConfig,
    load_source_config,
    load_uplift_config,
    load_uplift_merge_config,
    load_uplift_record_config,
)
from schemaorg_converter.uplift.config import UpliftMergeConfig


def parse_cli() -> tuple[
    str,
    FlatDataConfig
    | BiosamplesConfig
    | ApiFetchingConfig
    | GenericUpliftConfig
    | BiosamplesUpliftRecordConfig
    | UpliftMergeConfig,
    int,
]:
    parser = argparse.ArgumentParser(
        description="The schema.org converter provides functionality for harmonising "
                    "metadata from different sources to schema.org.")
    parser.add_argument(
        "phase",
        choices=["fetch", "load", "uplift_record", "uplift", "uplift_merge"],
        help="Pipeline phase to execute",
    )
    parser.add_argument("config", type=Path, help="Path to TOML config file")
    parser.add_argument(
        "--log-level",
        choices=["debug", "info", "warning", "error"],
        default="info",
        help="Set logging verbosity (default: info)",
    )
    args = parser.parse_args()
    logging_level = getattr(logging, args.log_level.upper())

    match args.phase:
        case "fetch" | "load":
            config = load_source_config(args.config)
        case "uplift_record":
            config = load_uplift_record_config(args.config)
        case "uplift":
            config = load_uplift_config(args.config)
        case "uplift_merge":
            config = load_uplift_merge_config(args.config)
        case _:
            raise ValueError(f"No config loader for phase {args.phase!r}")

    return args.phase, config, logging_level
