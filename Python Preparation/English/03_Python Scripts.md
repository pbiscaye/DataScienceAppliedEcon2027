# Python scripts

**Required time: about 10 minutes.** Learn to run a plain-text Python script and call a function from another Python file. Complete the separate setup guide first. No additional editor is needed.

## Core material: scripts and notebooks

A `.py` script is a plain-text file containing Python instructions/code. A `.ipynb` notebook contains code cells, Markdown, and saved outputs. Both use the same Python language and course environment.

To create your own `.py` script, use the Jupyter Launcher **Python File** option, or create a text file and rename it with a `.py` extension. You can also use Windows Notepad or macOS TextEdit in **Format > Make Plain Text** mode. Save as plain text, not a Word document or rich text, and use the `.py` extension. Check that the filename does not end in `.py.txt` (choose **All files** when saving in Notepad if necessary).

In the JupyterLab file browser, navigate up from your chosen `English` or `French` folder to `Python Preparation`, open the `Supporting files` folder, and open `preparation_example.py`. The example defines `double(number)` and then calls `print(double(3))`. The sentence in triple quotes, “Return twice the supplied number.”, documents what the function returns. You will learn function definitions in notebook 05; for now, notice that a definition stores instructions and a call uses them.

A notebook can display the value of its last expression, such as `double(3)`. A script needs `print(double(3))` to display that result in the terminal. An unprinted expression is evaluated but not automatically displayed.

## Demonstration: run in a terminal

In the terminal, navigate to your **course root**, which contains `pixi.toml` and `pixi.lock`, as described in the setup guide. Keep the supplied folder structure. Run:

```text
pixi run --locked python "Python Preparation/Supporting files/preparation_example.py"
```

The output is `6`. This starts a new Python process every time. It does not use variables from an open notebook. 

If you use an approved alternative environment, activate it and run `python "Python Preparation/Supporting files/preparation_example.py"` instead.

## Demonstration: run from a notebook

Create a temporary practice notebook **inside your chosen language folder, `Python Preparation/English/` or `Python Preparation/French/`** (you can use it again for the import below). Its working directory is that folder. In a code cell, enter and run the following:

```python
%run "../Supporting files/preparation_example.py" # This is the part you copy, not the ```Python or ``` below.
```

`%run` is a notebook/IPython command. It executes the script and prints the result, `6`. By default it runs the script with its own set of names (its namespace), then makes its variables and functions available in the notebook's persistent kernel. It does not start a new kernel. A fresh terminal execution and a notebook kernel therefore have different lifetimes.

## Demonstration: import and call

From that same practice notebook, run:

```python
from pathlib import Path
import sys
supporting = Path("../Supporting files").resolve()
if str(supporting) not in sys.path:
    sys.path.insert(0, str(supporting))
import preparation_example
print(preparation_example.double(4))
```

**Path configuration:** the lines from `from pathlib import Path` through `sys.path.insert(...)` tell Python where to find the shared supporting folder without changing the working directory. Understand their purpose and copy/reuse the code. You do not need to understand each individual operation yet.

**Main learning objective:** `import preparation_example` loads the module from the `py` script, and `preparation_example.double(4)` calls its function with an argument and returns a value. Imports execute top-level instructions once: on the first import, this simple example also prints `6` since this is explicitly called in the module. 

Then we explicitly call the function `double` from within `preparation_example` by using the period to note that the function we are calling comes from that module, and apply that function to the argument `4`. The result prints `8`. A repeated import normally reuses the already loaded module. Notebook 04 uses the same path pattern to inspect errors in imported scripts.

## Try it - 3.1

Before editing, predict what would change if you replaced the final `3` in the `preparation_example.py` script with `5`. Save the change and rerun the terminal command or `%run`. Then restore `3` and save. What would happen if you typed only `import preparation_example` again after editing the file?

Attempt this before consulting **3.1** in [Solutions.ipynb](Solutions.ipynb). A module already imported into a kernel does not automatically update when its source file changes. For this preparation, restart the kernel and rerun the path/import cells after editing an imported file. You do not need advanced module-reloading commands.

Save any personal practice file under its own name. You can now continue to notebook 04. Later examples do not depend on completing this activity.
