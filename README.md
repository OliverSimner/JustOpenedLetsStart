# JustOpenedLetsStart
JustOpenedLetsStart (JOLS) Is a template manager so you can start coding your project without having to make the same files over and over again

# Designed for windows

## Starter templates

Install the local project with `py -m pip install -e .`. Then run a template
command in the directory where you want its files created:

```text
jols --statichtml .
jols --node .
jols --react .
jols --rust .
jols --cpp .
jols --c .
jols --python .
jols --lua .
jols --github .
```

Each command creates a small starter for that technology. React projects use
Vite; C and C++ projects use CMake; `--github` adds issue and pull request
templates. For Node.js, `--nodejs` is an alias for `--node`; for C++,
`--cxx` is an alias for `--cpp`.

The static HTML template creates `index.html`, `css/style.css`,
`js/script.js`, and an `images` folder. Existing files are left untouched.
Replace `.` with another path to create the starter elsewhere. Run
`jols --help` to see the available options.
Run `jols -v` to print the installed version.

The GitHub Actions workflow runs tests for pull requests and published
releases, then builds and checks the package. To run it for a release, publish
a GitHub Release from the repository's **Releases** page.
