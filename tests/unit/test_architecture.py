"""Garde-fou architectural.
NE PAS SUPPRIMER : ce test fait partie des livrables notés du projet.
Il vérifie que le domaine ne sait rien du monde extérieur.
Si ce test échoue, ce n'est pas le test qu'il faut corriger.
"""

import ast
from pathlib import Path

DOMAIN = Path(__file__).resolve().parents[2] / "src" / "monapp" / "domain"

FORBIDDEN = {
    "fastapi",
    "pydantic",
    "sqlalchemy",
    "psycopg",
    "psycopg2",
    "requests",
    "httpx",
    "redis",
}


def _imported_modules(file: Path) -> set[str]:
    """Renvoie les modules racines importes par un fichier Python."""
    tree = ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            found.add(node.module.split(".")[0])
    return found


def test_the_domain_ignores_the_infrastructure():
    offences = []
    for file in sorted(DOMAIN.rglob("*.py")):
        for module in sorted(_imported_modules(file) & FORBIDDEN):
            offences.append(f"  {file.relative_to(DOMAIN.parents[2])} importe {module}")

    assert not offences, (
        "Le domaine doit rester indépendant du framework, de l'ORM et du reseau.\n"
        + "\n".join(offences)
        + "\n\nDéplacez ce code dans infrastructure/ ou interfaces/http/,"
        " et faites dépendre le domaine d'un port (typing.Protocol) a la place."
    )
