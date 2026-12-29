#!/usr/bin/env python3
"""Confere a estrutura do ReFlow-NestOS. Somente leitura, só biblioteca padrão."""
import json, pathlib, re, sys

RAIZ = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2]
problemas, avisos = [], []

def exige(rel):
    if not (RAIZ / rel).exists():
        problemas.append(f"faltando: {rel}")

for rel in ["README.md", "AGENTS.md", "CLAUDE.md", "CREDITOS.md", ".gitignore",
            ".reflow-nestos", ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json", "sistema/contrato-robo.md",
            "templates/catalogos/skills.md", "templates/catalogos/ferramentas.md"]:
    exige(rel)

versao = (RAIZ / ".reflow-nestos").read_text(encoding="utf-8").strip() if (RAIZ / ".reflow-nestos").exists() else ""
if not re.fullmatch(r"\d+\.\d+\.\d+", versao):
    problemas.append(f"versao invalida em .reflow-nestos: {versao!r}")

for rel in [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"]:
    try:
        dados = json.loads((RAIZ / rel).read_text(encoding="utf-8"))
        if rel.endswith("plugin.json"):
            if dados.get("name") != "reflow-nestos":
                problemas.append("plugin.json: name diferente de reflow-nestos")
            if dados.get("version") != versao:
                problemas.append("plugin.json: version diferente de .reflow-nestos")
    except Exception as e:
        problemas.append(f"{rel}: JSON invalido ({e})")

skills = sorted(p.parent.name for p in (RAIZ / "skills").glob("*/SKILL.md"))
if len(skills) != 24:
    problemas.append(f"esperadas 24 skills, encontradas {len(skills)}: {skills}")
for nome in skills:
    texto = (RAIZ / "skills" / nome / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\nname:\s*(.+)\ndescription:\s*(.+)\n---", texto)
    if not m:
        problemas.append(f"skills/{nome}: frontmatter name+description ausente ou fora do formato")
        continue
    if m.group(1).strip() != nome:
        problemas.append(f"skills/{nome}: name do frontmatter nao bate com a pasta")
    if len(m.group(2).strip()) < 40:
        avisos.append(f"skills/{nome}: description curta demais")

for rel in ["templates/workspace/_contexto/empresa.md",
            "templates/workspace/_contexto/preferencias.md",
            "templates/workspace/_contexto/agora.md",
            "templates/workspace/_contexto/estrategia.md",
            "templates/workspace/_contexto/integracoes.md",
            "templates/workspace/_contexto/infra.md",
            "templates/workspace/_contexto/marca/design-guide.md",
            "templates/workspace/_memoria/decisoes.md"]:
    exige(rel)
for perfil in ["solopreneur", "freelancer", "agencia", "empresa"]:
    exige(f"templates/perfis/{perfil}.md")

gitignore = (RAIZ / ".gitignore").read_text(encoding="utf-8") if (RAIZ / ".gitignore").exists() else ""
for padrao in [".env", "*.key", "node_modules/", ".claude/settings.local.json", ".origem"]:
    if padrao not in gitignore:
        problemas.append(f".gitignore sem o padrao {padrao}")

# Marcas das fontes de inspiracao so podem aparecer em CREDITOS.md.
marca = re.compile(r"\b(" + "mazy" + "os|" + "rat" + "os)\b", re.I)
# Padroes de segredo montados por partes para nao disparar a propria varredura.
segredos = [re.compile(p) for p in [
    "s" + "k-[A-Za-z0-9]{20,}",
    "gh" + "p_[A-Za-z0-9]{20,}",
    "AK" + "IA[0-9A-Z]{16}",
    "-----BEGIN [A-Z ]*PRIVATE" + " KEY-----",
    r"(?i)(api[_-]?key|secret|token|senha|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]",
]]
for caminho in sorted(RAIZ.rglob("*")):
    if not caminho.is_file() or ".git" in caminho.parts:
        continue
    if caminho.suffix not in {".md", ".json", ".py", ".txt", ""} and caminho.name != ".gitignore":
        continue
    texto = caminho.read_text(encoding="utf-8", errors="ignore")
    rel = caminho.relative_to(RAIZ)
    if caminho.name != "CREDITOS.md" and marca.search(texto):
        problemas.append(f"{rel}: marca de fonte fora de CREDITOS.md")
    for padrao in segredos:
        if padrao.search(texto):
            problemas.append(f"{rel}: possivel segredo ({padrao.pattern[:24]}...)")

print(f"Raiz conferida: {RAIZ}")
print(f"Versao: {versao} | Skills: {len(skills)}")
for a in avisos:
    print(f"AVISO: {a}")
if problemas:
    print("PROBLEMAS:")
    for p in problemas:
        print(f" - {p}")
    sys.exit(1)
print("OK: estrutura, frontmatter, JSONs, marcas e segredos conferidos.")
