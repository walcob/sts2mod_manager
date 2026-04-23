#!/bin/env/python
import glob
import mod


def _get_mods_in_directory(directory):
    return [mod.Mod(modFile) for modFile in glob.glob(f"{directory}/**/*.json")]
