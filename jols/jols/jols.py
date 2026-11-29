import argparse
import shutil
from pathlib import Path


__version__ = "1.0"
TEMPLATE_ROOT = Path(__file__).parent / "templates"
TEMPLATES = {
    "statichtml": TEMPLATE_ROOT / "statichtml",
    "github": TEMPLATE_ROOT / "github",
}


def create_template(template, destination):
    template_directory = TEMPLATES[template]
    if not template_directory.is_dir():
        raise FileNotFoundError(
            "Template files are missing: {}".format(template_directory)
        )

    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)

    for source_file in sorted(template_directory.rglob("*")):
        if not source_file.is_file():
            continue

        relative_path = source_file.relative_to(template_directory)
        destination_file = destination / relative_path
        destination_file.parent.mkdir(parents=True, exist_ok=True)
        try:
            with destination_file.open("xb") as output_file:
                with source_file.open("rb") as input_file:
                    shutil.copyfileobj(input_file, output_file)
        except FileExistsError:
            print("Skipped existing file: {}".format(destination_file))
        else:
            print("Created: {}".format(destination_file))


def create_static_html(destination):
    create_template("statichtml", destination)


def create_github(destination):
    create_template("github", destination)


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
        "--github",
        dest="template",
        action="store_const",
        const="github",
        help="create a GitHub starter with repository files",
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
