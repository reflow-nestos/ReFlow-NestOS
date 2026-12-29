#!/usr/bin/env python3
"""Copia as skills do ReFlow-NestOS para a pasta de um negocio.

Uso:
  python3 sincronizar-skills.py /caminho/do/negocio            # so mostra (padrao seguro)
  python3 sincronizar-skills.py /caminho/do/negocio --dry-run  # idem, explicito
  python3 sincronizar-skills.py /caminho/do/negocio --aplicar  # copia de verdade

Nunca apaga skill propria do usuario: so cria ou atualiza as 24 do produto
em <negocio>/.claude/skills/. Skills com outro nome ficam intactas.
"""
import argparse, pathlib, shutil, sys

origem = pathlib.Path(__file__).resolve().parents[2] / "skills"

def main():
    ap = argparse.ArgumentParser(description="Sincroniza as skills do ReFlow-NestOS para um negocio.")
    ap.add_argument("destino", help="pasta do negocio")
    ap.add_argument("--dry-run", action="store_true", help="so mostra o que faria (padrao)")
    ap.add_argument("--aplicar", action="store_true", help="copia de verdade")
    args = ap.parse_args()
    aplicar = args.aplicar and not args.dry_run
    destino = pathlib.Path(args.destino).expanduser().resolve()
    alvo = destino / ".claude" / "skills"
    if not origem.is_dir():
        print(f"ERRO: pasta de skills nao encontrada em {origem}"); return 1
    if not destino.is_dir():
        print(f"ERRO: destino nao existe: {destino}"); return 1
    novas = atualizadas = iguais = 0
    for skill in sorted(p for p in origem.iterdir() if (p / "SKILL.md").exists()):
        destino_skill = alvo / skill.name / "SKILL.md"
        conteudo = (skill / "SKILL.md").read_bytes()
        if not destino_skill.exists():
            novas += 1; acao = "criaria" if not aplicar else "criada"
        elif destino_skill.read_bytes() != conteudo:
            atualizadas += 1; acao = "atualizaria" if not aplicar else "atualizada"
        else:
            iguais += 1; continue
        print(f"{acao}: .claude/skills/{skill.name}/SKILL.md")
        if aplicar:
            destino_skill.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(skill / "SKILL.md", destino_skill)
    modo = "aplicado" if aplicar else "dry-run (nada foi copiado; use --aplicar para valer)"
    print(f"Resumo [{modo}]: {novas} novas, {atualizadas} atualizadas, {iguais} ja iguais.")
    print("Skills proprias do usuario com outro nome nao foram tocadas.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
