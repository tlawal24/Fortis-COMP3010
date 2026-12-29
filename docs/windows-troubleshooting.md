\# Fortis Windows Deployment Troubleshooting



\## Environment



\- Operating system: Windows

\- Python version: 3.14.2

\- Deployment: Local Python virtual environment

\- LLM dependency: llama-cpp-python 0.3.38



\## Issue 1: Automated Setup Failure



The initial setup.ps1 execution failed.



The application was subsequently launched manually:



python -m server.app



This allowed the backend and web interface to initialise.



\## Issue 2: Missing LLM Dependency



Although the Qwen GGUF model downloaded successfully,

Fortis failed to initialise the model.



Error:



ModuleNotFoundError: No module named 'llama\_cpp'



Investigation showed that llama-cpp-python was not installed

in the active virtual environment.



\## Issue 3: Windows Path-Length Error



The initial attempt to install llama-cpp-python failed

with an OSError involving a deeply nested file path.



Windows Long Path Support was enabled and verified

using the LongPathsEnabled registry setting.



\## Resolution



The dependency was installed using:



python -m pip install llama-cpp-python



Installation completed successfully.



The package import was verified using:



python -c "from llama\_cpp import Llama; print('llama\_cpp import successful')"



Result:



llama\_cpp import successful



\## Remaining Validation



The package import has been verified.



Successful Qwen model loading and AI-generated responses

still require testing.

