import argparse
from pathlib import Path


__version__ = "1.0"


TEMPLATES = {
    "statichtml": {
        "index.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Website</title>
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
    <main>
        <h1>Welcome</h1>
        <p>Your static website starts here.</p>
    </main>
    <script src="js/script.js"></script>
</body>
</html>
""",
        "css/style.css": """* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 2rem;
    font-family: system-ui, sans-serif;
}
""",
        "js/script.js": "// Add your JavaScript here.\n",
        "images/.gitkeep": "",
    },
    "nodejs": {
        "package.json": """{
  "name": "my-node-app",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "start": "node src/index.js"
  }
}
""",
        "src/index.js": """console.log("Hello from Node.js!");
""",
        ".gitignore": "node_modules/\n.env\n",
        "README.md": """# Node.js starter

Run `npm start` to start the application.
""",
    },
    "react": {
        "package.json": """{
  "name": "my-react-app",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^19.0.0",
    "react-dom": "^19.0.0"
  },
  "devDependencies": {
    "vite": "^7.0.0"
  }
}
""",
        "index.html": """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>My React App</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
""",
        "src/main.jsx": """import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import "./style.css";

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <App />
  </StrictMode>
);
""",
        "src/App.jsx": """export default function App() {
  return <h1>Welcome to React</h1>;
}
""",
        "src/style.css": """body {
  margin: 0;
  padding: 2rem;
  font-family: system-ui, sans-serif;
}
""",
        ".gitignore": "node_modules/\ndist/\n.env\n",
        "README.md": """# React starter

Run `npm install` once, then `npm run dev` to start the development server.
""",
    },
    "rust": {
        "Cargo.toml": """[package]
name = "my-rust-app"
version = "0.1.0"
edition = "2021"

[dependencies]
""",
        "src/main.rs": """fn main() {
    println!("Hello from Rust!");
}
""",
        ".gitignore": "/target\n",
        "README.md": """# Rust starter

Run `cargo run` to build and start the application.
""",
    },
    "cpp": {
        "CMakeLists.txt": """cmake_minimum_required(VERSION 3.16)
project(my_cpp_app LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(my_cpp_app src/main.cpp)
""",
        "src/main.cpp": """#include <iostream>

int main() {
    std::cout << "Hello from C++!" << std::endl;
    return 0;
}
""",
        "README.md": """# C++ starter

Build with `cmake -S . -B build` and `cmake --build build`.
""",
    },
    "c": {
        "CMakeLists.txt": """cmake_minimum_required(VERSION 3.16)
project(my_c_app LANGUAGES C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)

add_executable(my_c_app src/main.c)
""",
        "src/main.c": """#include <stdio.h>

int main(void) {
    puts("Hello from C!");
    return 0;
}
""",
        "README.md": """# C starter

Build with `cmake -S . -B build` and `cmake --build build`.
""",
    },
    "python": {
        "pyproject.toml": """[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "my-python-app"
version = "0.1.0"
requires-python = ">=3.8"

[tool.setuptools]
py-modules = ["main"]
""",
        "main.py": """def main():
    print("Hello from Python!")


if __name__ == "__main__":
    main()
""",
        "tests/test_main.py": """import unittest

from main import main


class MainTests(unittest.TestCase):
    def test_main_runs(self):
        main()


if __name__ == "__main__":
    unittest.main()
""",
        ".gitignore": "__pycache__/\n*.py[cod]\n.venv/\nbuild/\ndist/\n",
        "README.md": """# Python starter

Run `python main.py`. Run tests with `python -m unittest discover -s tests`.
""",
    },
    "lua": {
        "main.lua": """print("Hello from Lua!")
""",
        "README.md": """# Lua starter

Run `lua main.lua` to start the application.
""",
    },
    "github": {
        ".github/ISSUE_TEMPLATE/bug_report.yml": """name: Bug report
description: Report a problem
title: "[Bug]: "
labels: ["bug"]
body:
  - type: textarea
    id: problem
    attributes:
      label: What happened?
      description: Describe the problem and how to reproduce it.
    validations:
      required: true
""",
        ".github/ISSUE_TEMPLATE/feature_request.yml": """name: Feature request
description: Suggest an improvement
title: "[Feature]: "
labels: ["enhancement"]
body:
  - type: textarea
    id: idea
    attributes:
      label: What would you like?
      description: Describe the feature and why it would be useful.
    validations:
      required: true
""",
        ".github/PULL_REQUEST_TEMPLATE.md": """## What changed?

## How was it tested?
""",
        ".gitignore": ".env\n.DS_Store\n",
    },
}


def create_template(template, destination):
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)

    for relative_path, contents in TEMPLATES[template].items():
        file_path = destination / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with file_path.open("x", encoding="utf-8") as output_file:
                output_file.write(contents)
        except FileExistsError:
            print("Skipped existing file: {}".format(file_path))
        else:
            print("Created: {}".format(file_path))


def create_static_html(destination):
    create_template("statichtml", destination)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Create starter files for a project."
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version="jols {}".format(__version__),
    )
    template_options = parser.add_mutually_exclusive_group()
    template_options.add_argument(
        "--statichtml",
        dest="template",
        action="store_const",
        const="statichtml",
        help="create a static HTML, CSS, JavaScript, and images starter",
    )
    template_options.add_argument(
        "--node",
        "--nodejs",
        dest="template",
        action="store_const",
        const="nodejs",
        help="create a Node.js starter",
    )
    template_options.add_argument(
        "--react",
        dest="template",
        action="store_const",
        const="react",
        help="create a React and Vite starter",
    )
    template_options.add_argument(
        "--rust",
        dest="template",
        action="store_const",
        const="rust",
        help="create a Rust starter",
    )
    template_options.add_argument(
        "--cpp",
        "--cxx",
        dest="template",
        action="store_const",
        const="cpp",
        help="create a C++ and CMake starter",
    )
    template_options.add_argument(
        "--c",
        dest="template",
        action="store_const",
        const="c",
        help="create a C and CMake starter",
    )
    template_options.add_argument(
        "--python",
        dest="template",
        action="store_const",
        const="python",
        help="create a Python starter",
    )
    template_options.add_argument(
        "--lua",
        dest="template",
        action="store_const",
        const="lua",
        help="create a Lua starter",
    )
    template_options.add_argument(
        "--github",
        dest="template",
        action="store_const",
        const="github",
        help="create GitHub issue and pull request templates",
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="directory to create the starter files in (default: current directory)",
    )
    args = parser.parse_args(argv)

    if args.template is None:
        parser.print_help()
        return 0

    create_template(args.template, args.directory)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
