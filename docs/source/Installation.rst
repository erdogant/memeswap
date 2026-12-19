Installation Examples
#####################

Recommende is to install ``memeswap`` from an isolated Python environment using conda or Pyenv:

Create Conda Environment
**************************

.. code-block:: console

    conda create -n env_memeswap python=3.12
    conda activate env_memeswap


Create Pyenv Environment
**************************

.. code-block:: console

    # Create a new project directory
    mkdir my_memeswap_project
    cd my_memeswap_project

    # Create virtual environment
    python -m venv venv

    # Activate it
    # On macOS/Linux:
    source venv/bin/activate

    # On Windows:
    venv\Scripts\activate

    # Install memvid
    pip install memeswap


Pypi
**********************

.. code-block:: console

    # Install from Pypi:
    pip install memeswap

    # Force update to latest version
    pip install -U memeswap


Github Source
************************************

.. code-block:: console

    # Install directly from github
    pip install git+https://github.com/erdogant/memeswap



Skills
**********************

Developing with Agentic Skills with this library is possible.
The skills are bundled inside the `memeswap` package. It is automatically available when you install Thompson from PyPI.
First install the library as depicted above. Then you can install the skill locally or globally for the harness you want:

.. code-block:: console

    memeswap install skill --auto                       # detect + install locally
    memeswap install skill --auto --global              # detect + install globally (~/)
    memeswap install skill --global                     # install claude globally (default harness)
    memeswap install skill --harness opencode --global  # install opencode globally
    memeswap install skill --harness claude             # unchanged original behaviour


Uninstalling
################

Remove environment
**********************

.. code-block:: console

   # List all the active environments. memeswap should be listed.
   conda env list

   # Remove the memeswap environment
   conda env remove --name memeswap

   # List all the active environments. memeswap should be absent.
   conda env list


Remove installation
**********************

Note that the removal of the environment will also remove the ``memeswap`` installation.

.. code-block:: console

    # Install from Pypi:
    pip uninstall memeswap
