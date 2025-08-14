# Project Binder #
This is a simple Python script that helps you bundle all the important code files in a project into a single text file. I built it to be able to give AI tools (like LLMs) project-wide context. It skips irrelevant stuff like .git or .vscode folders and respects your .gitignore file, so you only get the files that matter.

## Features ##
* Lets you pick a project folder with a simple GUI.
* Scans the folder, respecting .gitignore and skipping directories like .git and .vscode.
* Collects only source files (e.g., .py, .c, .cpp, .h, .hpp, .java, .js, .ts).
* Outputs a clean text with the directory structure and file contents.

## Dependencies ##

`pip install pathspec`


I hope this saves you some time when working with code and AI tools! If you have ideas to improve it, feel free to contribute.