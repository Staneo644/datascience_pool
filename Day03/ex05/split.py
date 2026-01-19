import papermill as pm
import sys

if len(sys.argv) > 1:
    pm.execute_notebook(
        './script.ipynb',
        './script.ipynb',
        parameters={'param': sys.argv[1]}
    )
else:
    print("No parameter provided, skipping execution.")