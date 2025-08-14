import os
import tkinter as tk
from tkinter import filedialog
import pathspec

def load_gitignore(folder_path):
    gitignore_path = os.path.join(folder_path, '.gitignore')
    if os.path.exists(gitignore_path):
        with open(gitignore_path, 'r', encoding='utf-8', errors='ignore') as f:
            return pathspec.PathSpec.from_lines('gitwildmatch', f)
    return None

def create_project_text_file(folder_path, output_file='project.txt', include_extensions=None):
    if include_extensions is None:
        include_extensions = {'.py', '.c', '.cpp', '.h', '.hpp', '.java', '.js', '.ts'}  # Default source/header extensions
    gitignore_spec = load_gitignore(folder_path)
    
    with open(output_file, 'w', encoding='utf-8') as outfile:
        # Directory structure
        outfile.write("Directory Structure:\n")
        for root, dirs, files in os.walk(folder_path):
            # Exclude hand picked directories
            if ".git" in dirs:
                dirs.remove(".git")
            if ".vscode" in dirs:
                dirs.remove(".vscode")

            rel_root = os.path.relpath(root, folder_path)
            
            # Skip ignored dirs
            if gitignore_spec and gitignore_spec.match_file(rel_root):
                continue
            level = rel_root.count(os.sep) if rel_root != '.' else 0
            indent = ' ' * 4 * level
            outfile.write(f"{indent}{os.path.basename(root)}/\n")
            subindent = ' ' * 4 * (level + 1)
            for f in files:
                # Skip ignored files
                if gitignore_spec and gitignore_spec.match_file(os.path.join(rel_root, f)):
                    continue 
                if os.path.splitext(f)[1].lower() in include_extensions:
                    outfile.write(f"{subindent}{f}\n")
        outfile.write("\nFile Contents:\n\n")
        
        # File contents
        for root, _, files in os.walk(folder_path):
            rel_root = os.path.relpath(root, folder_path)
            if gitignore_spec and gitignore_spec.match_file(rel_root):
                continue
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, folder_path)
                if gitignore_spec and gitignore_spec.match_file(rel_path):
                    continue
                if os.path.isfile(file_path) and os.path.splitext(file)[1].lower() in include_extensions:
                    outfile.write(f"--- {rel_path} ---\n")
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as infile:
                            outfile.write(infile.read())
                        outfile.write("\n\n")
                    except Exception as e:
                        outfile.write(f"Error reading file: {e}\n\n")

root = tk.Tk()
root.withdraw()
folder = filedialog.askdirectory(title="Select Project Folder")
output_file = f"{folder.split("/")[-1]}" + ".txt"
if folder:
    create_project_text_file(folder, output_file)
    print(f"Created {output_file} from {folder}")