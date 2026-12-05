# Contexto do projeto (ganchos de vídeo)

Esta skill se adapta ao seu negócio pelo arquivo de contexto do projeto (`CONTEXTO-DO-PROJETO.md` na raiz,
ou o caminho em `CONTEXTO_PROJETO`). Sem ele, o método funciona com o briefing da conversa; o contexto só
evita repetir perguntas.

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
| --- | --- | --- | --- |
| `marca.nome` | Nome que aparece em CTA, assinatura e cartão final | Empresa Exemplo | Não: usar "a marca" |
| `marca.descricao` | O que a marca faz e para quem; base da promessa | clínica veterinária de bairro | Não: perguntar o tema |
| `marca.tom_de_voz` | Registro da fala e do texto de tela | direto e próximo | Não: perguntar |
| `marca.palavras_evitar` | Termos e promessas que a marca não usa | "garantido", "milagre" | Não |
| `marca.config_visual` | `marca.json` com cor, fonte e logo da abertura, cartão e thumbnail | `marca.json` | Não: paleta neutra, aviso |
| `publico.principal` | Quem assiste; define vocabulário, exemplo e promessa | donos de pequenas lojas | Sim para roteiro completo |
| `publico.nivel` | Quanto contexto antes do conceito | iniciante | Não |
| `mercado.idioma` | Idioma e variante da fala, do texto de tela e das buscas de referência | pt-PT, es-MX, pt-BR | Sim (padrão: idioma do pedido) |
| `mercado.segmento` | Exemplos e analogias do nicho | saúde, SaaS B2B, varejo | Não |
| `canais.ativos` | Destinos (Reels, Shorts, TikTok, YouTube, LinkedIn); define duração, proporção e leitura sem som | YouTube, Reels | Sim para fechar duração |
| `oferta.provas` | Números e casos citáveis, cada um com fonte | "320 clientes atendidos em 2025 (relatório interno)" | Não: sem prova, demonstração ou exemplo rotulado |
| `operacao.aprovacao` | Quem revisa antes de gravar e de publicar | dono do canal | Sim, antes de publicar |
| `operacao.regras_do_projeto` | Regras de publicação, direito de imagem e promessa do projeto | arquivo de guardrails | Não |

Campo faltante e necessário: pergunte só ele e ofereça gravar. Nunca invente valores.

## Fontes primárias consultadas no método

- TikTok for Business, [Creative Codes](https://ads.tiktok.com/business/en-US/creative-codes): estrutura gancho,
  corpo e fechamento; som como recurso criativo. É orientação de anúncios do TikTok, não prova universal para
  todo vídeo nem garantia de alcance.
- YouTube Help, [Measure key moments for audience retention](https://support.google.com/youtube/answer/9314415?hl=en):
  retenção por momento e comparação contextual entre vídeos. A disponibilidade de dados depende do vídeo; não
  estabelece taxa universal de sucesso.

Taxonomia, seis opções, dois cenários e nota /10 são decisões editoriais desta skill, não achado científico.
Revalide a orientação atual de plataforma quando ela for necessária à peça; não congele tendências no método.

## O que a skill complementa

| Skill vizinha | Cobertura | Lacuna que esta skill preenche |
| --- | --- | --- |
| Roteiro de vídeo do canal (se existir no projeto) | case, material rico, podcast e demonstração; tabela de produção | método transversal de ganchos, direção e storyboard |
| `roteiro-motion-design` | gancho, retenção, áudio e direção de animação | aberturas filmadas por canal sensorial |
| `video-storytelling` (externa) | mundo visual persistente e continuidade espacial | ideação multimodal de aberturas |
| Estratégia de criativo para mídia paga (externa) | ângulos e formatos de anúncio por segmento | roteiro e storyboard |

Método transferível com gatilho distinto ("gancho visual/auditivo/viral"); não duplica formatos do canal nem
as regras de animação.

## Roteiro-guia e voz

Para conteúdo apresentado por uma pessoa que desenvolve as ideias, o padrão é o guia por tópicos e subtópicos,
sem fala exata, preservando o estilo pessoal; texto fechado fica disponível quando pedido ou necessário à
locução sincronizada. Método em [roteiro-guia](roteiro-guia.md). A voz vem da ficha de voz da pessoa ou da
marca, se existir (`marca.tom_de_voz`): contexto antes de ferramenta, anúncio breve do percurso, conexão,
exemplo cotidiano quando útil, limite causal e próxima decisão. Expressões recorrentes são descritivas, não
quotas. O guia melhora sequência, concisão e transições; não imita outro criador nem inventa opinião ou
experiência da pessoa que assina.

## Lições de canais de referência de educação e negócios

Ao estudar canais de referência escolhidos pelo usuário, adapte técnica, nunca bordão, tom de alarme, cifras,
paleta ou promessa de desempenho. Padrões que costumam transferir bem:

- **Problema próximo, crença, exemplo e consequência concreta.** Variar lista, comparação, giro e decisão
  conforme a pergunta; evitar polarização e alarme.
- **Percurso anunciado, conceito, fonte, exemplo numérico, condições e cenários.** Útil para organizar o
  raciocínio; números e comparações exigem pesquisa própria.
- **Mapa ou tela progressivos, exemplo mínimo, falha, opções e critério.** Conecta processo, dados e
  tecnologia; relato pessoal e lista solta dependem de insumo real.
- **Acontecimento → relações do sistema → consequência profissional → hipótese e teste**, para notícia. A
  leitura de documentos e a previsão pertencem à peça; autentique a notícia e os documentos antes de
  transportar alegações para conteúdo factual.

Abrir pelo problema e entregar utilidade cedo; o quadro cresce com o raciocínio; perguntas de passagem
organizam a fala; título, capa e abertura confirmam a mesma promessa. Lista de critérios não substitui
explicação e tópicos não viram prosa de teleprompter. O encaixe é hipótese editorial até uma gravação piloto
e uma avaliação humana; eficácia exige dados posteriores.

## Direção integrada pelo contexto

Estilos de roteiro, thumbnail, gravação, didática e modelo de vídeo seguem o contexto
([direção por contexto](direcao-por-contexto.md)); não há estilo único obrigatório. Modelos de partida:

| Contexto | Modelo de partida | Aplicação das referências |
| --- | --- | --- |
| Falha na passagem entre duas áreas da operação | Apresentador + caso mínimo + mapa progressivo | Concretude, sequência e desenho progressivo |
| Conceito de sistemas, dados ou processo | Apresentador + quadro e analogia delimitada | Didática progressiva com a voz de quem assina |
| Novidade do setor | Fonte comentada + mapa de atores + consequência prática | Critérios e ressalvas; interpretação separada do fato |
| Rotina em ferramenta ou integração | Captura real + passos verificáveis + erro e teste | Exemplo mínimo e execução; contexto antes de ferramenta |
| Escolha entre soluções ou processos | Tabela de critérios + decisão condicional | Ranking só com critérios declarados |
| Bastidor de uma decisão | Conversa frontal ou visita + relato real fornecido | Proximidade e restrições do relato; nunca inventar a história |
| Lista de erros ou checagem | Apresentador + itens progressivos com exemplo | Lista explicada, sem coleção de hacks nem quantidade artificial |
| Case de operação | Entrevista ou visita + mecanismo e prova documentada | Resultados dependem de fonte e autorização |

Identidade visual: valores exatos de cor, fonte e logo vêm do `marca.json` (`marca.config_visual`) e das
regras visuais do projeto; não são duplicados aqui. A fotografia mantém a pessoa íntegra, sem recorte de corpo
sobre fundo artificial. Rosto é opção de autoria, não obrigação de expressão exagerada. Não copie paleta,
composição ou material dos canais estudados.

A matriz é decisão editorial baseada em amostra exploratória: adequação do som, da duração e da
naturalidade exige gravação real, e engajamento exige dados.

## Cartões de leitura e YAPPING

Ampliação do método com roteiro de leitura mais fácil, tópicos de referência e YAPPING adaptado ao tema:
cartão de gravação e notas factuais separados em [roteiro-guia](roteiro-guia.md) e abordagem por tema em
[YAPPING por tema](yapping-por-tema.md). Adapte conversa argumentativa a opinião, explicação a conceito,
comentário com fonte a notícia, história a relato real e passos verificáveis a tutorial. Não incorpore
promessas de retenção em tempo fixo nem regras absolutas sobre conselhos, cumprimentos e frases sem contexto.
Naturalidade, duração e engajamento continuam pendentes de gravação e dados.

## YouTube longo

Método de roteiro longo em [YouTube longo](youtube-longo.md); edição em `../producao-de-video/references/edicao-youtube-longo.md`;
thumbnail em `../thumbnails-youtube/`, por ter gatilho distinto (direção, geração e conferência da imagem).

Padrões aproveitados de benchmarks de canais de análise: combinação contradição + demonstração + consequência
no gancho, contraponto como bloco próprio, CTA depois do valor, capítulos como perguntas e recurso de edição
escolhido pela função. Limites a respeitar ao montar um benchmark próprio: amostra dos vídeos mais recentes
fica presa ao noticiário da semana, ritmo de fala e percentuais vindos de transcrição automática exigem
conferência, e nenhum número do benchmark entra em peça ou vira regra.

Séries são hipóteses até a pessoa responsável escolher, por exemplo: "O mercado mudou" (transformação
estrutural), "Testei na prática" (experimento real documentado), "O problema que ninguém vê" (investigação e
contraponto), "Isso muda o seu trabalho" (consequência para o profissional) e "Como é construído por dentro"
(arquitetura e integração). O posicionamento de série deve ser coerente com `marca.descricao`.
