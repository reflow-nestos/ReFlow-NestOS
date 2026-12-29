---
name: criar-skill
description: Cria ou melhora uma skill do negócio a partir de um processo descrito pelo dono; use quando pedirem criar skill, transformar um processo em habilidade, ou ajustar uma skill que não está funcionando.
---

# criar-skill

## Objetivo
Transformar um jeito de trabalhar em instrução reutilizável, clara o bastante para qualquer agente executar igual.

## Antes de começar, leia
As skills existentes (para seguir o mesmo formato), `_contexto/preferencias.md` e o processo que o dono descrever.

## Passo a passo
1. Entenda o processo: o que dispara a tarefa, o que entra, o que sai e o que nunca pode acontecer.
2. Escreva a skill em `.claude/skills/<nome>/SKILL.md` com frontmatter `name` e `description` de uma linha com os gatilhos de uso, e corpo com objetivo, o que ler antes, passo a passo, entrega e regras.
3. Deixe explícito onde o dono aprova: qualquer publicação, envio ou gasto exige OK antes, com prévia.
4. Teste a skill com um caso real e ajuste o texto onde o agente tropeçar.
5. Registre a skill nova no diário e avise como chamá-la.

## Entrega
Skill criada e testada, com o comando ou frase que a dispara.

## Regras e limites
- Skill boa é curta e direta; se passar de uma tela de leitura, provavelmente são duas skills.
- Não copie texto de skill de terceiros; escreva a partir do processo do dono.
- Nunca invente dado que não esteja nos arquivos ou na conversa; se faltar, pergunte ou marque como pendente.
- Nada de publicar, enviar ou gastar em nome do dono sem o OK explícito dele, com prévia mostrada antes.
