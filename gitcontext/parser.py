from pathlib import Path

import tree_sitter_javascript as js
import tree_sitter_python as py
import tree_sitter_typescript as ts
from tree_sitter import Language, Parser

from .config import MAX_UNIT_LINES

LANGUAGES = {
    ".py": Language(py.language()),
    ".js": Language(js.language()),
    ".jsx": Language(js.language()),
    ".ts": Language(ts.language_typescript()),
    ".tsx": Language(ts.language_tsx()),
}
DEFINITIONS = {
    "function_definition", "class_definition", "function_declaration",
    "class_declaration", "method_definition", "lexical_declaration",
    "expression_statement",
}


def find_spans(path: str, text: str) -> list[tuple[int, int]]:
    suffix = Path(path).suffix
    if suffix not in LANGUAGES:
        return []
    spans = []

    def visit(node):
        for child in node.named_children:
            inner = child
            if child.type in {"decorated_definition", "export_statement"}:
                inner = (child.child_by_field_name("definition")
                         or child.child_by_field_name("declaration") or child)
            if inner.type not in DEFINITIONS:
                continue
            start, end = child.start_point[0], child.end_point[0] + 1
            body = inner.child_by_field_name("body")
            if "class" in inner.type and end - start > MAX_UNIT_LINES and body:
                visit(body)  # big class: split into its methods
            elif end - start > 2:
                spans.append((start, end))

    tree = Parser(LANGUAGES[suffix]).parse(text.encode("utf-8"))
    visit(tree.root_node)
    return spans