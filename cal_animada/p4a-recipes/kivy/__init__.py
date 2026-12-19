from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pythonforandroid


_UPSTREAM_RECIPE_DIR = (
    Path(pythonforandroid.__file__).resolve().parent / "recipes" / "kivy"
)
_upstream_spec = spec_from_file_location(
    "pythonforandroid_upstream_kivy",
    _UPSTREAM_RECIPE_DIR / "__init__.py",
)
if _upstream_spec is None or _upstream_spec.loader is None:
    raise ImportError("Could not load python-for-android's Kivy recipe")

_upstream_module = module_from_spec(_upstream_spec)
_upstream_spec.loader.exec_module(_upstream_module)


class KivyRecipe(_upstream_module.KivyRecipe):
    python_depends = [
        dependency
        for dependency in _upstream_module.KivyRecipe.python_depends
        if dependency != "requests"
    ]

    def get_recipe_dir(self):
        return str(_UPSTREAM_RECIPE_DIR)


recipe = KivyRecipe()
