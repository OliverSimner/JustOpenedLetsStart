# JustOpenedLetsStart
JustOpenedLetsStart (JOLS) is a command-line template manager that helps you start coding without repeatedly creating the same files.

## Installation

Install JOLS with:

```shell
python -m pip install jols
```

## Usage

Create a template in the current directory, or specify a destination directory:

```shell
jols --statichtml [directory]
jols --github [directory]
```

Omit `[directory]` to create the template in the current directory.

## Available templates

There are currently two templates, with more planned.

| Template | Option | Files created |
| --- | --- | --- |
| Static HTML | `--statichtml` | Favicon, HTML skeleton, CSS, and JavaScript files |
| GitHub basic files | `--github` | `.gitignore`, `LICENSE`, `README.md`, and `.env` |

[Suggest more in Discussions](https://github.com/OliverSimner/JustOpenedLetsStart/discussions).