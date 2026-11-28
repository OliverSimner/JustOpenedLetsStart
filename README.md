# JustOpenedLetsStart
JustOpenedLetsStart (JOLS) Is a template manager so you can start coding your project without having to make the same files over and over again

# Designed for windows

## Static HTML starter

Run this in the
directory where you want the starter files created:

```text
jols --statichtml .
```

It creates `index.html`, `css/style.css`, `js/script.js`, an `images` folder,
and a favicon. Existing files are left untouched. Replace `.` with another
path to create the starter elsewhere. Run `jols -v` to print the version.

The GitHub Actions workflow runs tests for pull requests and published
releases, then builds and checks the package. On a published release it also
uploads the distributions to PyPI using trusted publishing (no PyPI API token
is stored in GitHub).

To publish, create a GitHub environment named `pypi`, register the repository
as a PyPI trusted publisher, and publish a GitHub Release. After the first
release, install the package with:

```text
pip install jols
```

### First PyPI release

1. In GitHub repository settings, create an environment named `pypi`.
2. On PyPI's **Publishing** page, add a pending GitHub publisher for project
   `jols`, owner `OliverSimner`, repository `JustOpenedLetsStart`, workflow
   `release-checks.yml`, and environment `pypi`.
3. Publish a GitHub Release with the tag `v1.0`. The workflow tests and builds
   the package, then publishes it to PyPI using OIDC.

### Template source layout

The static starter files live in `jols/jols/templates/statichtml/` and keep
the same folder structure users receive. To add another template, add its
files under `templates/`, register the directory in `TEMPLATES`, and add its
CLI option in `jols/jols/jols.py`. `MANIFEST.in` includes template files in
distributions.
