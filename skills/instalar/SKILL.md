---
name: instalar
description: Instala o ReFlow-NestOS na pasta do negócio com uma entrevista guiada; use no primeiro uso, quando pedirem instalar, configurar, começar do zero ou quando o contexto ainda estiver vazio.
---

# instalar

## Objetivo
Deixar o sistema pronto e conhecendo o negócio: estrutura de pastas criada e arquivos de contexto preenchidos a partir de uma conversa curta com o dono.

## Antes de começar, leia
A pasta atual (para ver se já existe estrutura) e `templates/workspace/` deste repositório, que guarda os modelos iniciais.

## Passo a passo
1. Confira a pasta atual. Se já existir `_contexto/` preenchido, pergunte se o dono quer complementar o que falta ou recomeçar do zero; nunca sobrescreva conteúdo dele sem essa resposta.
2. A pasta do negócio é uma pasta NOVA, fora e separada da pasta clonada deste repositório — nunca instale dentro do clone. Se o dono não disser o nome, crie `meu-negocio/` ao lado do clone e avise onde ficou. Copie o esqueleto de `templates/workspace/` para lá sem substituir arquivo existente: `_contexto/`, `_memoria/`, `clientes/`, `conteudo/`, `saidas/`, `dados/` e o `.gitignore`, mais o `AGENTS.md` e o `CLAUDE.md` da raiz deste repositório.
3. Conduza a entrevista em tom de conversa, uma pergunta de cada vez, esperando a resposta. Não despeje a lista inteira de uma vez. Não chame o dono por nenhum nome que ele não tenha dito nesta conversa.
4. Pergunta 1 — formato da operação. Pergunte exatamente assim, com as opções numeradas, para a pessoa só responder o número: "Como é o formato da sua operação? 1) Toco tudo sozinho 2) Atendo clientes como freelancer 3) Tenho uma equipe pequena que entrega para vários clientes 4) É uma empresa com setores". A resposta escolhe o modelo em `templates/perfis/`.
5. Pergunta 2 — o negócio em uma frase: se um vizinho perguntasse o que você faz, como você responderia?
6. Pergunta 3 — quem paga: descreva o cliente de verdade, quem hoje compra de você, sem personagem inventado.
7. Pergunta 4 — equipe: é só você ou tem mais gente? Se tem, quem faz o quê?
8. Pergunta 5 — seu jeito de escrever: cole um texto real e recente seu, uma legenda, um e-mail para cliente, qualquer coisa. É dele que o sistema aprende o tom.
9. Pergunta 6 — o que evitar: que tipo de frase ou palavra você não suporta ver num texto seu?
10. Pergunta 7 — gargalo: o que hoje mais trava o crescimento do negócio?
11. Pergunta 8 — tarefa repetitiva: o que você repete toda semana e adoraria tirar das costas?
12. Pergunta 9 — identidade visual: já tem cores e fonte definidas? Tem logo? Se tiver arquivo, peça para colocar em `_contexto/marca/logo.png` ou `.svg`.
13. Pergunta 10 — cópia de segurança: quer guardar o trabalho no GitHub? É opcional; se quiser, a skill `salvar` cuida disso depois. Nunca peça senha ou token no chat.
14. Se uma resposta vier vaga, peça um exemplo concreto uma única vez e siga com o que vier. Não transforme a entrevista em interrogatório.
15. Preencha os arquivos: empresa e cliente em `_contexto/empresa.md`; tom de voz derivado do exemplo real e lista do que evitar em `_contexto/preferencias.md`; gargalo e prioridade em `_contexto/estrategia.md`; cores, fonte e logo em `_contexto/marca/design-guide.md`; ponto de partida em `_contexto/agora.md`. Tire o marcador `NAO CONFIGURADO` dos arquivos preenchidos.
16. Aplique o modelo de perfil escolhido como base do contexto, adaptando nomes e pastas ao que o dono contou.
17. Feche com um resumo curto do que foi criado e preenchido, e sugira o próximo passo natural: `iniciar` para abrir o dia ou `mapear-rotinas` para atacar a tarefa repetitiva citada.

## Entrega
Resumo do que foi configurado, onde cada informação ficou salva e qual é o próximo passo sugerido. Se a identidade visual ficou em branco, avise que dá para preencher depois em `_contexto/marca/design-guide.md`.

## Regras e limites
- Não invente resposta que o dono não deu; campo sem resposta fica marcado como pendente, não preenchido com chute.
- Nunca sobrescreva arquivo com conteúdo do dono sem ele autorizar.
- A entrevista inteira deve caber em poucos minutos; resposta curta é resposta válida.
- Nunca invente dado que não esteja nos arquivos ou na conversa; se faltar, pergunte ou marque como pendente.
- Nada de publicar, enviar ou gastar em nome do dono sem o OK explícito dele, com prévia mostrada antes.
