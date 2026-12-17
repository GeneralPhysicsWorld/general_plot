# Installation

Python 3.9 or newer. Matplotlib, NumPy and SciPy install as dependencies.

Every command names a tag. The tags are listed at [github.com/GeneralPhysicsWorld/general_plot/tags](https://github.com/GeneralPhysicsWorld/general_plot/tags). A tag gives the same figures on every computer, and a project changes the version only when it changes the tag.

| Need | Section |
| --- | --- |
| try it in an environment | [pip](#pip) |
| a project that uses it | [Project dependency](#project-dependency) |
| a conda environment | [conda](#conda) |
| replace a submodule | [From a submodule](#from-a-submodule) |
| change the library itself | [Development](#development) |

## pip

```bash
pip install "general-plot @ git+https://github.com/GeneralPhysicsWorld/general_plot.git@v0.5.0"
```

With an extra, for projects that read HDF5 runs:

```bash
pip install "general-plot[data] @ git+https://github.com/GeneralPhysicsWorld/general_plot.git@v0.5.0"
```

| Extra | Adds |
| --- | --- |
| `data` | h5py and pandas for HDF5, run catalogs and figure data |
| `extra` | scienceplots, sympy, pandas, seaborn, matplotlib-label-lines |
| `dev` | pytest and ruff |
| `all` | all of the above |

`extra` and `all` do not install from the tag v0.5.0, which names a package that does not exist. They install from `main` and from later tags.

## Project dependency

In `pyproject.toml`:

```toml
[project]
dependencies = [
    "general-plot[data] @ git+https://github.com/GeneralPhysicsWorld/general_plot.git@v0.5.0",
]
```

The quoted line also works in `requirements.txt`, without the quotes. Figures are often needed by one task only. The line then goes into an optional dependency, and the rest of the project installs without Matplotlib:

```toml
[project.optional-dependencies]
plot = ["general-plot @ git+https://github.com/GeneralPhysicsWorld/general_plot.git@v0.5.0"]
```

## conda

The package is not on a conda channel. Conda installs its dependencies, and pip adds the package, from `environment.yml`:

```yaml
name: my-project
channels: [conda-forge]
dependencies:
  - python=3.12
  - matplotlib
  - scipy
  - pip
  - pip:
      - "general-plot @ git+https://github.com/GeneralPhysicsWorld/general_plot.git@v0.5.0"
```

```bash
conda env create -f environment.yml
```

## Check

```bash
python -c "import general_plot; print(general_plot.__version__)"
```

On a computer without a display, such as a cluster node, set `MPLBACKEND=Agg`.

## Update

Change the tag in the dependency line and install again.

## From a submodule

Run these commands in the root of the project. Adjust the folder when the submodule lies elsewhere. The first one prints local changes, which the others would delete.

```bash
git -C deps/general_plot status --short
git submodule deinit -f deps/general_plot
git rm -f deps/general_plot
rm -rf .git/modules/deps/general_plot
```

Then add the [project dependency](#project-dependency), and remove every `sys.path` line that led to the submodule. The import `general_plot` stays the same.

## Development

```bash
git clone https://github.com/GeneralPhysicsWorld/general_plot.git
cd general_plot
pip install -e ".[all]"
pytest
ruff check .
```

To try a local copy in another project, run `pip install -e ../general_plot` in the environment of that project.
