# The Lazy Reader

The Lazy Reader is an illustrated guide to the AIHC Haskell compiler.
[Read the guide](https://lazy.aihc.app/).
[Read the AIHC manual](https://docs.aihc.app/).

## Local preview

Install the Python packages in a virtual environment.
Then start the local MkDocs server.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdocs serve
```

Open <http://127.0.0.1:8000/>.

## AIHC release

The playgrounds use one version of the hosted AIHC web kit.
To update the version, change the `KIT` URL in `src/javascripts/play.js`.
Use a version from the [AIHC releases](https://github.com/ai-haskell-compiler/aihc/releases).

The GitHub workflow builds the site and tests all four playgrounds in Chromium.
A pull request run also provides the static site as a preview artifact.
