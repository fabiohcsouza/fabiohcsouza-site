"""Who may import whom (docs/architecture.md, "Layers"): a feature stays apart from the others."""

import ast

import pytest

from app.infrastructure.config import APP

SHARED = {"infrastructure", "content", "modules.common"}
MAY_IMPORT = {"infrastructure": set(), "content": {"infrastructure"}, "modules.common": SHARED}  # besides itself


def _layer(parts: tuple[str, ...]) -> str:
    return ".".join(parts[:2]) if parts[0] == "modules" else parts[0]


def _imports(path) -> set[str]:
    package, found = ("app", *path.relative_to(APP).parent.parts), set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.ImportFrom):
            above = package[:len(package) - node.level + 1] if node.level else ()
            root, *module = filter(None, (*above, *(node.module or "").split(".")))
            if root == "app":
                found |= {_layer((*module, name.name)) for name in node.names}
    return found


@pytest.mark.parametrize("path", sorted(APP.glob("[!_m]*/**/*.py")) + sorted(APP.glob("modules/**/*.py")),
                         ids=lambda p: p.relative_to(APP).as_posix())
def test_imports_follow_the_layers(path):
    layer, used = _layer(path.relative_to(APP).parts), _imports(path)
    if layer == "wiring":
        assert all(x.startswith("modules.") for x in used)
    elif layer != "interfaces":
        assert used <= MAY_IMPORT.get(layer, SHARED) | {layer}
