# Compatibility shim: delegate to package `recommender.chatbot_streamlit`
from importlib import import_module

# Re-export everything for backward compatibility
mod = import_module('recommender.chatbot_streamlit')
from recommender.chatbot_streamlit import *  # noqa: F401,F403

# If executed as a script, delegate to the package module
if __name__ == '__main__':
    import runpy
    runpy.run_module('recommender.chatbot_streamlit', run_name='__main__')
