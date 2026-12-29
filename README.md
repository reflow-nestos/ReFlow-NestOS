# ReFlow-NestOS

O ReFlow-NestOS é um sistema de trabalho para o seu negócio dentro do agente
de IA que você já usa. Ele guarda, em arquivos de texto na sua própria pasta,
quem é a sua empresa, como você gosta de escrever, qual é o foco do momento
e o que já foi decidido. Com esse contexto, o agente deixa de começar do zero
a cada conversa e passa a ajudar no trabalho repetitivo: conteúdo, propostas,
anúncios, relatórios, prospecção e organização da rotina.

Você não precisa saber programar. Precisa responder algumas perguntas sobre o
negócio na instalação e depois pedir as coisas em português, do seu jeito.

## Como instalar

### No Claude Code (plugin)

Quando o repositório estiver acessível para você, abra o Claude Code em
qualquer pasta e rode:

```
/plugin install reflow-nestos --marketplace reflow-nestos/ReFlow-NestOS
```

> Nesta fase o repositório ainda é privado e está em teste. Se o comando não
> encontrar o plugin, use a instalação por pasta abaixo, que funciona igual.

Depois, crie uma pasta com o nome do seu negócio, abra o Claude Code dentro
dela e chame a instalação:

```
/reflow-nestos:instalar
```

### Por clone ou zip (Codex e outros agentes)

1. Baixe ou clone este repositório e descompacte onde você guarda seus projetos.
2. Abra a pasta no seu agente (Codex, Claude Code ou outro que leia arquivos).
3. Peça: "leia e siga o arquivo skills/instalar/SKILL.md".

O agente monta a estrutura na pasta do seu negócio e conduz a entrevista.

## A entrevista de instalação

Leva poucos minutos e é uma conversa, não um formulário. O agente pergunta,
uma coisa de cada vez: que tipo de operação você toca, o que o negócio
entrega, quem paga por isso, se você trabalha sozinho ou com equipe, um
exemplo real de como você escreve, o que você não quer ver nos textos, qual
é o maior gargalo de hoje, qual tarefa repetida você quer tirar das costas e
como está a identidade visual (cores, fonte, logo). No fim, as respostas viram
arquivos de contexto que o sistema lê em toda sessão. Você pode corrigir
qualquer coisa depois, falando normalmente: o agente salva a correção no
lugar certo, com a sua confirmação.

## As skills

São 24 habilidades prontas. As de sistema cuidam da casa; as de negócio
cuidam do trabalho.

**Sistema:** instalar, iniciar, atualizar, salvar, novo-projeto,
mapear-rotinas, faxina, compartilhar, criar-skill.

**Negócio:** carrossel, publicar-tema, seo, responder-avaliacoes,
aprovar-post, anuncio-google, relatorio-ads, prospecta-maps,
proposta-comercial, slide, roteiro-post, publicar-site, publicar-instagram,
analisar-dados, email-profissional.

Tarefa que se repete e ainda não tem skill pode virar uma nova com
`criar-skill` ou pelo mapeamento de rotinas.

## Estrutura de pastas

Depois da instalação, a pasta do seu negócio fica assim:

```
seu-negocio/
  AGENTS.md          regras do sistema e mapa de onde fica cada coisa
  CLAUDE.md          aponta para o AGENTS.md
  _contexto/         o que o sistema sabe: empresa, preferências, foco,
                     estratégia, integrações, infraestrutura e marca/
  _memoria/          o que aconteceu: diário por dia, decisões e recados
  clientes/          um projeto ou cliente por pasta
  conteudo/          peças de conteúdo em produção
  saidas/            entregas prontas (relatórios, propostas, arquivos finais)
  dados/             planilhas e arquivos brutos que você recebe
```

Neste repositório ficam ainda `skills/` (as 24 habilidades), `templates/`
(modelos usados na instalação), `sistema/` (regras internas, changelog e
scripts de conferência) e `.claude-plugin/` (o manifesto do plugin).

## Privacidade

Tudo mora em arquivos de texto na sua pasta, no seu computador. Nada é
enviado para fora por conta própria: publicar, mandar mensagem ou gastar
dinheiro só acontece com o seu OK, depois de ver a prévia. Guardar uma cópia
no GitHub é opcional e quem decide é você; chaves, senhas e arquivos `.env`
ficam fora do versionamento pelo `.gitignore` que já vem pronto.

## Versão

0.1.0 — primeira versão de teste. O histórico fica em `sistema/changelog/`.
