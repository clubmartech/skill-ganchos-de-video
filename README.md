# ganchos-de-video

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Vídeo**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Cria roteiros de vídeo orientados a atenção e retenção, combinando ganchos visuais, textuais, verbais, auditivos e narrativos com cenários, cenas filmáveis, storyboard, thumbnails e direção de gravação/didática pelo contexto.

**Quando usar.** Use para "roteiro com gancho viral", "gancho visual", "gancho textual", "gancho auditivo", "abertura que prende", "roteiro viral", "storyboard com ganchos", "estilo de vídeo pelo contexto" ou "melhorar o gancho deste vídeo".

**Quando não usar.** NÃO use para apenas renderizar ou editar (`producao-de-video`), nem substituir o roteiro especializado de animação (`roteiro-motion-design`) ou a produção editorial do canal.

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Informe o tema, o público, o canal (Reels, Shorts, YouTube longo) e a duração; se houver contexto de marca no projeto, a skill o lê sozinha.
2. Peça ganchos, ou o roteiro completo com ganchos, e diga o tipo de apresentação: texto fechado ou roteiro-guia por tópicos.
3. Escolha entre as variações e confira o veto: o gancho abre uma tensão nova ou só repete a capa?
4. Em vídeo longo, rode o medidor de ritmo no texto e confira se a abertura cabe em cerca de 30 segundos.

## Exemplo

**Pedido ao agente:**

> Cinco ganchos para um Reels de uma loja de bicicletas em Curitiba sobre o erro de calibrar o pneu pela pressão máxima impressa na lateral.

**O que você recebe:**

Cinco aberturas de 3 s, uma por mecanismo (contradição, erro comum, consequência, demonstração, pergunta aberta), cada uma com a primeira tela sugerida e o motivo de funcionar. Marcação da recomendada, aviso de que a pressão ideal deve vir do manual do fabricante e um fecho que reabre a pergunta do gancho.

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`ganchos-de-video/` neste repositório ou `~/.claude/skills/ganchos-de-video/` depois de instalar):

```bash
python3 scripts/medir_ritmo.py --help
```

## O que vem no repositório

```
SKILL.md
references/
  aberturas-por-categoria.md
  auditor-de-tedio.md
  banco-de-padroes.md
  contexto-do-projeto.md
  direcao-por-contexto.md
  exemplo-e-aceite.md
  formatos-de-video.md
  formatos-posicionamento.md
  ideacao-e-retencao.md
  interface.md
  modelo-de-entrega.md
  modelos-de-roteiro-reels.md
  roteiro-guia.md
  tipos-de-gancho.md
  yapping-por-tema.md
  youtube-longo.md
scripts/
  medir_ritmo.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `marca.nome` | Empresa Exemplo |
| `marca.descricao` | uma frase sobre o que a empresa faz e para quem |
| `marca.tom_de_voz` | ex.: direto e próximo; técnico e sóbrio; divertido |
| `marca.palavras_evitar` | termos que a marca não usa |
| `marca.config_visual` | caminho do `marca.json` (paleta, fontes, logo) |
| `publico.principal` | quem compra/usa, em uma frase |
| `publico.nivel` | iniciante, intermediário, avançado |
| `mercado.idioma` | ex.: pt-BR, pt-PT, es-MX, en-US |
| `mercado.segmento` | ex.: educação, SaaS B2B, varejo, saúde |
| `canais.ativos` | site, blog, e-mail, Instagram, LinkedIn, YouTube, WhatsApp, comunidade, mídia paga… |
| `oferta.provas` | números e casos que podem ser citados, cada um com fonte |
| `operacao.aprovacao` | quem aprova antes de publicar |
| `operacao.regras_do_projeto` | arquivo de regras/guardrails do projeto, se houver |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

Esta skill **não lê variável de ambiente**.

## Identidade visual (`marca.json`)

Os scripts e modelos visuais leem cores, fontes e logo do `marca.json` (caminho em `MARCA_CONFIG`; padrão
`marca.json` na raiz do projeto). Sem ele, usam uma paleta neutra e avisam. Partida: `marca.exemplo.json`
deste repositório. Para criar a identidade do zero, use a skill
[`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca).

## Requisitos

**Python 3.10+** — os scripts usam só a biblioteca padrão.

## Instalação

```bash
gh repo clone clubmartech/skill-ganchos-de-video
cd skill-ganchos-de-video
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `ganchos-de-video` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`acervo-de-midia`](https://github.com/clubmartech/skill-acervo-de-midia)
- [`componentes-visuais-layout`](https://github.com/clubmartech/skill-componentes-visuais-layout)
- [`exigencia-de-evidencia`](https://github.com/clubmartech/skill-exigencia-de-evidencia)
- [`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca)
- [`producao-de-video`](https://github.com/clubmartech/skill-producao-de-video)
- [`redacao-editorial`](https://github.com/clubmartech/skill-redacao-editorial)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)
- [`roteiro-motion-design`](https://github.com/clubmartech/skill-roteiro-motion-design)
- [`simplificacao-tecnica`](https://github.com/clubmartech/skill-simplificacao-tecnica)
- [`thumbnails-youtube`](https://github.com/clubmartech/skill-thumbnails-youtube)

Complementares de terceiros, opcionais (se instaladas, a skill aproveita): `video-storytelling`.

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
