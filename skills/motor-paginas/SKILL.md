---
name: motor-paginas
description: Motor gráfico de criação de páginas da Win7 — landing pages, sites, páginas inteligentes com assistente de IA, prévias e redesigns. Toda landing page sai inteligente (campo de pergunta com texto e microfone). Reúne tudo o que já foi aprendido nos projetos do Viny (padrão de LP Win7, site de hospital com assistente, laboratório com assistente, dentista 24h, clínica de proctologia, clínica de audiologia, Consulta Win7, site Win7 MED, hospital oftalmológico, escola bilíngue, chef de gastronomia) e orquestra as skills de design, motion, copy, CRO e SEO já instaladas. Use SEMPRE que o pedido envolver criar, refazer, ajustar, revisar ou publicar landing page, LP, site, página de captação, home, hero, banner, layout, seção, página de cliente, prévia, "site inteligente", assistente na página ou motion de página — mesmo que o Viny não diga "motor" nem "skill". Não use para vídeo (isso é motor-videos) nem para campanhas de anúncio.
---

# Motor de Páginas

Este motor existe porque as páginas que o Viny aprovou nasceram sempre do mesmo caminho, e as que ele reprovou nasceram de atalhos (desenhar de memória, inventar seção, exagerar no motion, publicar sem conferir no celular). O motor é o caminho aprovado, em ordem, com os pontos onde cada skill instalada entra.

Tudo em português do Brasil: resposta, texto de tela, comentário, mensagem de commit.

## Regra da casa desde 08/12/2026: toda landing page sai inteligente

Decisão do Viny: **toda landing page criada por qualquer motor da Win7 (este, o robô 3 do Cérebro, o padrão Win7, o núcleo) sai como landing page inteligente**: campo de pergunta no estilo de prompt (campo de texto + botão de microfone para perguntar por áudio) e a resposta aparecendo dentro da própria página. Não é mais um tipo de página à parte, é o padrão. LP sem o campo só se o Viny pedir expressamente para aquela página.

O que isso exige em cada página: `references/assistente-ia.md`, seção "Padrão obrigatório". O componente pronto para copiar está em `assets/campo-pergunta/` (`exemplo.html` + `LEIA-ME.md`).

## Antes de qualquer coisa: que tipo de página é?

| Pedido | Caminho | Base |
|---|---|---|
| LP de captação de cliente Win7 MED (clínica, exame, saúde, negócio local) | **Padrão Win7** | `construtor-lp/PADRAO-LP-WIN7.md` + `publicado-v6` |
| Cliente que já passou por onboarding (pasta em `Desktop\Clientes\<nome>`) | **Robô 3** (skill `robo3`, no `cerebro-win7med`) | perfis em `motor2-execucao/elegante/segmentos.json` |
| LP com persona própria e IA ligada (persona do cliente) | **Núcleo de LPs inteligentes** | `lps-inteligentes/nucleo` + tenant em `inteligentes/<slug>` |
| Site de várias páginas, hospital, institucional, com painel | **Site inteligente** | `site-hospital`, `laboratorio-atendimento-ia` |
| Página premium fora do padrão (escola, hospital, gastronomia, evento) | **Autoral** | processo de design de alto nível abaixo |

Leia `references/bases-e-ferramentas.md` para os caminhos exatos de cada base e script. Confira que o arquivo existe antes de recomendar: as bases mudam.

Se o projeto tem `AGENTS.md` e `ESTADO.md`, leia os dois primeiro. Eles mandam sobre este motor. Decisão registrada em ADR também manda.

## O caminho, em sete passos

### 1. Ler tudo do cliente
Onboarding, ficha, plano, transcrição da reunião, observações, PDFs em Downloads/Desktop. O Viny disse que isso "faz toda diferença": é daí que saem os detalhes que tornam a página do cliente e não genérica (as marcas de elétricos da oficina de lanternagem vieram da transcrição). Copy escrita antes de ler os documentos já teve de ser refeita (clínica de saúde, uma médica cliente).

Dados do cliente entram por pasta local. Não peça Google Drive.

### 2. Ir à fonte real da marca
Abra o Instagram, o site e o material da marca no navegador. Baixe logo, posts e fotos oficiais e **abra cada imagem** para extrair paleta exata, tipografia, motivos gráficos e tom. Desenhar de memória ou de descrição produziu duas versões reprovadas da escola bilíngue ("verde-escuro com dourado, luxo genérico"); a aprovada veio de olhar os posts.

Cores e acabamento saem da logo. O layout muda **por segmento**: clínica de imagem, oficina, escola e restaurante não podem ter a mesma composição. Segmento novo no robô 3 ganha perfil com composição principal diferente de todos os outros.

### 3. Definir a estrutura
Ordem padrão de LP: **banner → campo de pergunta com IA → depoimentos → logos (convênios, parceiros ou marcas) → localização**, com cabeçalho, barra fixa e pop-up do padrão. O campo de pergunta (texto + microfone) é obrigatório em toda LP e fica logo abaixo do banner, ou dentro dele quando o layout pedir. Depoimentos vêm logo depois do banner, mesmo "em produção". Seção fora do padrão só entra se o Viny pedir; pode deixar pronta, fora da página.

Site: a home é curta e não repete o que já tem página no menu. O maior diferencial (o assistente, quando há) fica logo abaixo do banner.

A primeira tela mostra a chamada principal e a mídia sem rolar. Texto à esquerda, mídia à direita; no celular: título → texto → mídia → botões. Vídeo nunca cortado.

Detalhes e a lista do que ele já aprovou e reprovou: `references/preferencias-viny.md`.

### 4. Escolher a direção visual com as skills certas
Carregue as skills em vez de improvisar. Ordem que funcionou:

1. `information-architecture` (biblioteca) — o que vai em cada página
2. `frontend-design` — direção estética
3. `apple-design` / `emil-design-eng` (biblioteca) — acabamento e detalhe
4. `taste-skill` e `avoid-ai-design` — tirar a cara de IA
5. `copywriting`, `cro`, `ux-copy`, `forms` — texto, conversão e formulário
6. `artifact-design` — quando a entrega for um artifact

As da biblioteca ficam em `Documents\Claude\biblioteca-design\skills\<nome>\SKILL.md` (leia o arquivo com Read; não estão instaladas globalmente). O `LEIA-ME.md` de lá traz as 24 regras anti-IA. `hallmark` só nos modos `audit` e `study`. Mapa completo em `references/skills-e-recursos.md`.

Exceção consciente ao anti-IA: a cidade em cor de destaque no H1 é marca da Win7 e fica.

### 5. Construir
- HTML/CSS/JS estático por padrão (a hospedagem `<conta de hospedagem>` não tem Node; servidor lá é PHP).
- Tokens de cor vindos da logo; um elemento memorável por página; sem emoji, sem ícone decorativo, sem numeração 01/02/03, sem eyebrow em caixa alta.
- Mobile-first. Nada de rolagem horizontal.
- Formulário: o `win7-form.js` do padrão, copiado sem editar. Todo contato leva ao formulário de WhatsApp da Win7.
- Entrega em arquivo único compartilhável: embutir assets em base64 e manter `template.html` + `assets/` para refazer.

**Motion**: carregue `design-motion-principles` e `motion-design` para decidir, e `gsap-core` / `gsap-scrolltrigger` / `gsap-timeline` / `gsap-plugins` / `gsap-performance` para implementar. "Cinematográfico" para o Viny é entrada suave e elegante: uma animação orquestrada por página, só `transform` e `opacity`, `prefers-reduced-motion` respeitado. Zoom, pin agressivo, título gigante e página longa já foram reprovados. GSAP vai em `assets/vendor` (a CSP só aceita script próprio).

Assistente de IA na página (obrigatório em toda LP): leia `references/assistente-ia.md` antes de desenhar a interação. Resumo: campo de pergunta com botão de microfone, conversa **dentro da página** (caixa de resposta abaixo do campo), nunca janelinha de chat flutuante, e toda resposta leva ao formulário de WhatsApp da Win7.

Saúde: leia `references/compliance.md` antes de escrever uma linha de copy. Especialidade médica só com RQE confirmado.

### 6. Conferir de verdade
Nunca peça ao Viny para conferir: confira e mostre a prova.

- Capturas reais por seção em **375, 768 e 1440** (o padrão completo usa 320, 375, 414, 768, 1024, 1440). `scrollWidth <= innerWidth` em todas.
- Console sem erro; imagens carregadas e com `alt`; contraste; foco visível.
- Formulário: envio válido gera exatamente um `win7_lead`; telefone inválido gera zero.
- Campo de pergunta: existe na página, cabe em 375 px sem cortar o botão de microfone, responde a uma pergunta de teste dentro da página, a resposta abre o formulário de WhatsApp, e o microfone pede permissão e escreve a pergunta (em navegador sem suporte, o botão some e o texto continua funcionando).
- Anti-IA: `node .claude/skills/avoid-ai-design/scripts/detect.mjs <index.html>` sem achados (no `construtor-lp`).
- Motion: conferir com Playwright no Edge (`channel='msedge'`). O navegador do app fotografa atrasado e o Chromium do Playwright não toca H.264.
- Captura de página inteira deixa imagem lazy em branco: capture por seção.

Lista completa e as armadilhas já pagas: `references/licoes-tecnicas.md`.

### 7. Publicar (só com ordem)
Publicação, DNS, copy final e nome do assistente são decisões do Viny. Prévia pode; domínio só com o ok dele.

- HostGator `<conta de hospedagem>` e DNS da Win7: pelos scripts com token (`cpanel.py`, `cloudflare.py`, `publicar.py`), nunca abrindo o cPanel no Chrome.
- Edite sempre a versão que está **no servidor** (baixe antes, compare, depois publique): outras pessoas editam direto lá.
- Depois de publicar: testar a URL pública, o formulário e o evento no endereço final.
- Prévia e painel com `noindex`.

Passo a passo de deploy em `references/licoes-tecnicas.md`.

## Regras que valem sempre

- **Toda LP é inteligente**: campo de pergunta com texto e microfone, resposta dentro da página. Vale para todos os motores.
- **Responsivo de verdade**: celular, tablet e desktop, conferido em ~375 px antes de dizer que está pronto.
- **Nada inventado**: número, convênio, CRM, depoimento, selo, endereço, foto de médico. Faltou dado, pergunte ou marque "dado a confirmar".
- **Painel**: o painel usa a identidade Win7 MED; a landing mantém a identidade do cliente.
- **Persona/avatar**: o Viny cria a imagem (ChatGPT) e os vídeos (Veo). Aqui se mandam os prompts e se encaixa. Sem serviço pago de lip sync.
- **Escopo**: mexa só no cliente pedido.
- **Agentes**: cada subagente com o modelo declarado (Haiku pesquisa, Sonnet mecânico, Opus construção, Fable só dado sensível/segurança).
- **Ideia nova de produto** (não uma página a mais): conselho de 5 agentes antes do plano.
- "É só uma pergunta" → responda, não execute. "Replica o HTML que te mandei" → replique a interação como está.

## Referências

| Arquivo | Quando ler |
|---|---|
| `references/preferencias-viny.md` | Antes de definir layout, cor, tipografia, motion e copy |
| `references/bases-e-ferramentas.md` | Para achar o modelo, núcleo ou script de cada tipo de página |
| `references/licoes-tecnicas.md` | Antes de formulário, rastreamento, SEO, vídeo na página, QA e deploy |
| `references/assistente-ia.md` | Em toda LP (o campo de pergunta é obrigatório) e em site com assistente |
| `references/compliance.md` | Todo cliente de saúde; depoimentos, fotos, LGPD |
| `references/skills-e-recursos.md` | Para escolher skill, biblioteca de efeito, fonte, foto ou ferramenta de QA |
