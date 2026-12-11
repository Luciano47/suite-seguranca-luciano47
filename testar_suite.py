#!/usr/bin/env python3
"""Teste de prova da Suíte de Segurança: confere que README e página
apontam para os 8 programas e as demos, e que a licença MIT está presente."""
import pathlib, sys

base = pathlib.Path(__file__).parent
readme = (base / "README.md").read_text(encoding="utf-8")
pagina = (base / "docs" / "index.html").read_text(encoding="utf-8")
licenca = (base / "LICENSE").read_text(encoding="utf-8")

repos = [
    "analisador-logs-seguranca", "seguranca-php-cpp-java",
    "fortaleza-criptografia", "cofre-fortaleza", "fortaleza-docker",
    "fortaleza-bancos-de-dados", "udbs-seguranca-bancos-de-dados",
    "protecao-seguranca-banco-de-dados",
]
demos = [
    "luciano47.github.io/fortaleza-criptografia",
    "luciano47.github.io/protecao-seguranca-banco-de-dados",
]

checks = []
for repo in repos:
    checks.append((f"README cita {repo}", repo in readme))
    checks.append((f"página cita {repo}", repo in pagina))
for demo in demos:
    checks.append((f"demo {demo} na página", demo in pagina))
checks.append(("licença MIT presente", "MIT License" in licenca))
checks.append(("copyright Luciano Alves Bucci", "Luciano Alves Bucci" in licenca))
checks.append(("página em pt-BR", 'lang="pt-BR"' in pagina))

falhas = [nome for nome, ok in checks if not ok]
for nome, ok in checks:
    print(("✅ " if ok else "❌ ") + nome)
print(f"\n{len(checks) - len(falhas)}/{len(checks)} verificações aprovadas")
sys.exit(1 if falhas else 0)
