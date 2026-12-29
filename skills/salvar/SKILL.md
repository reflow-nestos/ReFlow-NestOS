---
name: salvar
description: Guarda o trabalho no Git com commit e push para o GitHub, se o dono tiver ligado; use quando pedirem salvar, sincronizar, subir para o GitHub, commit ou backup.
---

# salvar

## Objetivo
Manter uma cópia versionada do negócio fora da máquina, sem o dono precisar saber git.

## Antes de começar, leia
O estado do repositório local (`git status`) e `_contexto/integracoes.md`, para saber se o GitHub já foi ligado.

## Passo a passo
1. Se o GitHub nunca foi ligado e o dono não pediu, não insista: guardar cópia é escolha dele.
2. Confira se a pasta já é um repositório git. Se não for, pergunte se ele já tem um repositório criado no GitHub para esta pasta ou se prefere criar um privado novo, e guie pelo caminho escolhido.
3. Mostre em linguagem simples o que mudou desde o último salvamento e confirme antes de commitar.
4. Antes de adicionar arquivos, confira se nenhum segredo entrou na lista: `.env`, chaves e credenciais ficam de fora sempre.
5. Faça o commit com mensagem curta que descreva a mudança e o push para a branch principal.
6. Confirme com o endereço do repositório para o dono conferir.

## Entrega
Confirmação do que foi salvo e o link do repositório, ou aviso claro do que impediu.

## Regras e limites
- Nunca use push forçado nem apague histórico sem pedido explícito do dono.
- Se o remoto tiver mudança que a pasta local não tem, pare e explique antes de qualquer tentativa de juntar.
- Nunca peça senha ou token no chat; autenticação é pelo caminho oficial do GitHub.
- Nunca invente dado que não esteja nos arquivos ou na conversa; se faltar, pergunte ou marque como pendente.
- Nada de publicar, enviar ou gastar em nome do dono sem o OK explícito dele, com prévia mostrada antes.
