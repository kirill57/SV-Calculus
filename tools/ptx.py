"""Run the PreTeXt CLI with a compatibility fix for Runestone Services.

Since December 2026 the Runestone CDN serves webpack_static_imports.xml with an
XML encoding declaration.  PreTeXt 2.53.0 (the version pinned in
requirements.txt) passes that file to lxml as text, and lxml rejects text that
carries an encoding declaration, so `pretext build web` stops with

    fatal: Unicode strings with encoding declaration are not supported.

This wrapper removes the declaration in memory and then calls the ordinary CLI.
The installed package is unchanged.  Usage mirrors the CLI:

    python tools/ptx.py build web --no-generate
    python tools/ptx.py generate latex-image -t web -q
"""

import re

import pretext.core as core_package
from pretext.core import pretext as core

_original_query = core.query_runestone_services


def _query_without_declaration(services_url):
    text = _original_query(services_url)
    return re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", text)


core.query_runestone_services = _query_without_declaration
core_package.query_runestone_services = _query_without_declaration

from pretext.cli import main  # noqa: E402  (import after the patch)

if __name__ == "__main__":
    main()
