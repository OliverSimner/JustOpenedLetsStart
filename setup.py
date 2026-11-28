from setuptools import find_packages, setup

setup(
    name="jols",
    version="1.0",
    include_package_data=True,
    python_requires='>=3.8',
    packages=find_packages(where="jols"),
    package_dir={"": "jols"},
    license="MIT",
    license_files=["LICENSE"],
    author="Oliver Simner",
    author_email="dev@oliversimner.com",
    description="JustOpenedLetsStart (JOLS) Is a template manager so you can start coding your project without having to make the same files over and over again",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    project_urls={
        "Source": "https://github.com/OliverSimner/JustOpenedLetsStart",
        "Issues": "https://github.com/OliverSimner/JustOpenedLetsStart/issues",
    },
    entry_points={
        "console_scripts": [
            "jols=jols.jols:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "Operating System :: OS Independent",
    ],
)