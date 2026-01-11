# Compatibility shim: delegate to package `recommender.data_utils`
from importlib import import_module

# Import everything from the package module for backward compatibility
mod = import_module('recommender.data_utils')

# Re-export names
from recommender.data_utils import *  # noqa: F401,F403

# Delegate running as script to the package module
if __name__ == '__main__':
    import runpy
    runpy.run_module('recommender.data_utils', run_name='__main__')
