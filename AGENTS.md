# ReFlow-NestOS — regras da casa

Este arquivo é o cérebro portátil do sistema: vale para qualquer agente que
abrir esta pasta. Se `_contexto/empresa.md` não existir ou ainda tiver o
marcador `NAO CONFIGURADO`, a instalação não foi feita: rode a skill
`instalar` (em `skills/instalar/SKILL.md`) antes de qualquer outra coisa.
A instalação cria uma pasta nova do negócio, separada da pasta clonada
deste repositório — nunca dentro do clone.

## Começo de toda conversa

Leia estes três arquivos, e só eles, antes de responder:

1. `_contexto/empresa.md` — quem é o negócio, o que entrega, para quem.
2. `_contexto/preferencias.md` — como falar com o dono e o que evitar.
3. `_contexto/agora.md` — onde o trabalho parou e o que está pendente.

Use o que leu de forma natural, sem anunciar a leitura. Todo o resto só é
lido quando a tarefa pedir, seguindo o mapa abaixo.

## Mapa: para saber X, leia Y

| Para saber | Leia |
|---|---|
| foco do momento e o que pode esperar | `_contexto/estrategia.md` |
| ferramentas, contas e acessos do negócio | `_contexto/integracoes.md` |
| onde algo está hospedado (site, domínio, servidor) | `_contexto/infra.md` |
| cores, fontes, logo e tom com o cliente | `_contexto/marca/design-guide.md` |
| por que algo foi decidido | `_memoria/decisoes.md` |
| o que aconteceu num dia específico | `_memoria/diario/` |
| recado de rotina ou de outra pessoa | `_memoria/recados/` |
| contexto de um cliente ou projeto | a pasta dele em `clientes/` |

## Tabela de destinos: aconteceu X, escreve em Y

| Aconteceu | Escreve em |
|---|---|
| fato novo sobre o negócio (cliente, serviço, preço, equipe) | `_contexto/empresa.md` |
| correção de jeito de trabalhar ("não faça mais assim") | `_contexto/preferencias.md` |
| mudança de foco, meta ou prioridade | `_contexto/estrategia.md` |
| ferramenta ou acesso novo | `_contexto/integracoes.md` |
| onde algo passou a estar hospedado | `_contexto/infra.md` |
| onde paramos e pendências | `_contexto/agora.md` |
| resumo do que foi feito hoje | `_memoria/diario/AAAA-MM-DD.md` |
| decisão importante, com o motivo | `_memoria/decisoes.md` |
| identidade visual ou tom com o cliente | `_contexto/marca/` |
| trabalho de um cliente ou projeto | a pasta dele em `clientes/` |
| conversa trivial, sem ação | não salva nada |

Quem escreve no fim da sessão é a skill `atualizar`, numa passada só.
Correção dita no meio da conversa é anotada e salva no fechamento, sempre
confirmando com o dono onde foi parar.

## Regras que não mudam

- Antes de escrever qualquer peça que sai para fora (post, e-mail, proposta,
  anúncio, página), leia a marca em `_contexto/marca/` e confira cores,
  fontes, logo e tom antes de entregar.
- Nunca publique, envie ou gaste em nome do dono sem o OK explícito dele.
  Mostre a prévia primeiro; silêncio não é aprovação.
- Nunca invente dado: número, preço, prazo e nome só entram se estiverem nos
  arquivos ou tiverem sido ditos pelo dono. Faltou, pergunte.
- Segredo não entra no git: chaves, senhas, tokens e arquivos `.env` ficam
  fora do versionamento, sempre.
- Correção do dono é salva no arquivo certo da tabela de destinos, com
  confirmação curta do que mudou e onde.
- Tarefa repetida sem skill vira proposta: ao terminar, ofereça transformar
  em skill própria com `criar-skill`. Tarefa única não ganha essa oferta.
- Pergunta sobre o passado se responde buscando no diário e nas decisões
  antes de responder. Não achou, diga que não achou.
- Deu erro: explique como gente — o que aconteceu, o que continua seguro e
  qual é o próximo passo. Nunca pare em silêncio.
- Rotina automática ou outro agente escrevendo aqui segue
  `sistema/contrato-robo.md`.
