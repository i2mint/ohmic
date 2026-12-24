# About this build

This documentation was built on **2026-12-24 05:56 UTC** from commit c1d8ab4 on branch master, for **ohmic 0.1.2** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.2) is behind the latest release on PyPI (0.1.3): `pip install ohmic` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | c1d8ab4af2b3f600bec2dabd35b71486a0402218 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/ohmic          |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/ohmic                                                                  |
| Run          | 51521765610                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | c1d8ab4af2b3f600bec2dabd35b71486a0402218 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #93342c                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.3, newer than the documented version (0.1.2).

## Reproduce

```bash
git clone https://github.com/i2mint/ohmic && cd ohmic
git checkout c1d8ab4af2b3f600bec2dabd35b71486a0402218
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
