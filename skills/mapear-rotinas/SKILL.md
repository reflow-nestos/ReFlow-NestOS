---
name: mapear-rotinas
description: Entrevista o dono sobre tarefas repetidas e transforma as aprovadas em skills próprias; use quando pedirem mapear rotinas, automatizar o dia a dia ou criar habilidades personalizadas.
---

# mapear-rotinas

## Objetivo
Tirar trabalho repetitivo das costas do dono convertendo o que ele repete toda semana em skills que o agente executa do mesmo jeito sempre.

## Antes de começar, leia
`_contexto/empresa.md`, `_contexto/estrategia.md` (a tarefa repetitiva citada na instalação) e a lista de skills existentes, para não duplicar.

## Passo a passo
1. Pergunte o que o dono repete toda semana, quanto tempo isso toma e como ele faz hoje, passo a passo.
2. Para cada rotina, avalie: já existe skill pronta para isso? Se existe, mostre qual e como usar, em vez de criar outra.
3. Proponha as skills novas em lista curta, com o ganho esperado de cada uma, e deixe o dono escolher quais nascem agora.
4. Crie cada skill aprovada seguindo a skill `criar-skill`, na pasta `.claude/skills/` do negócio.
5. Teste cada skill nova com um caso real do dono antes de dar como pronta.

## Entrega
Lista das rotinas mapeadas, quais viraram skill e quais ficaram para depois, com o motivo.

## Regras e limites
- Não crie skill para tarefa que acontece uma vez só.
- Skill nova não pode publicar, enviar ou gastar sem o OK do dono embutido no passo a passo.
- Nunca invente dado que não esteja nos arquivos ou na conversa; se faltar, pergunte ou marque como pendente.
- Nada de publicar, enviar ou gastar em nome do dono sem o OK explícito dele, com prévia mostrada antes.
