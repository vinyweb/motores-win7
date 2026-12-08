# Assistente de IA na página (padrão da casa)

Cada cliente tem a sua persona, com nome proprio. O nome é aprovado pelo Viny.

## Padrão obrigatório (desde 08/12/2026): toda LP sai inteligente

Decisão do Viny. Vale para todos os motores de landing page da Win7: este, o robô 3 do Cérebro Win7, o padrão Win7 e o núcleo.

**O mínimo que toda LP tem**
- Campo de pergunta no estilo de prompt: texto + botão de microfone + botão de perguntar, com duas ou três sugestões.
- Resposta **dentro da página**, em cartão logo abaixo do campo, com "Limpar conversa" e o aviso de resposta automática.
- Lugar: logo abaixo do banner ou dentro dele. Em página com ordem de seções conferida por máquina (robô 3), vai **dentro do banner**, para depoimentos continuarem sendo a primeira seção.
- Toda resposta leva ao formulário de WhatsApp da Win7, com a dúvida no texto da mensagem. Exceção: urgência (192 e 188).
- Respostas só com dado confirmado do cliente. Preço, horário, preparo e cobertura de plano nunca em número: "a equipe confirma pelo WhatsApp".
- Microfone pelo reconhecimento de voz do navegador em pt-BR (`SpeechRecognition` / `webkitSpeechRecognition`); onde não existe, o botão some e o texto continua. Voz pelo servidor só quando o cliente tem o núcleo com voz ligada.
- O campo **não é um `<form>`**: a conferência das páginas reprova formulário que não seja o da Win7. Use um bloco `role="search"` e trate Enter e o clique.
- Sem dependência externa: o código vai dentro da página ou em `assets/` (a CSP só aceita script próprio).
- Eventos no dataLayer: `pergunta_ia` (com o tema, nunca o texto digitado), `pergunta_voz`, `pergunta_whatsapp`.

**Três níveis, do mais simples ao completo**

| Nível | Quando | Onde está |
|---|---|---|
| Catálogo na página, sem servidor | Toda LP nova, página estática, robô 3 | **`assets/campo-pergunta/` deste motor** (`exemplo.html` abre sozinho e `LEIA-ME.md` diz o que copiar). Origem: `cerebro-win7med\motor2-execucao\motor\lp-elegante.js` (bloco "campo de pergunta") + `elegante\tema.html` (marcador `{{PERGUNTA}}`), ADR-011 do Cérebro. Copiar daqui para LP autoral ou do padrão Win7 |
| Núcleo com catálogo aprovado e persona | Cliente com persona própria (nome aprovado pelo Viny), painel e leads | `lps-inteligentes\nucleo` (`site-comum\assistente.mjs`, `voz-lis.mjs`, `atendimento\motor-audio.mjs`; campo montado em `ferramentas\montar-tenant.mjs`, função `busca`) + tenant em `inteligentes\<slug>` |
| Núcleo com IA e voz ligadas | Só com ok do Viny (custo e termos) | mesmo núcleo, `agente.json` com `ia.ligada` e `voz.ouvir` |

**Conferência do campo (entra no passo 6 do motor)**: existe; o microfone cabe em 375 px; uma pergunta de teste responde dentro da página; o botão da resposta abre o formulário com a dúvida no texto; urgência não abre formulário; sem erro de console.

**O que não muda sozinho**: página já publicada só ganha o campo quando o Viny mandar remontar e republicar aquela página.

## Formato da conversa

- **Dentro da página**, como no Claude e no GPT: campo de pergunta + cartão de resposta logo abaixo + campo de continuação ("Faça outra pergunta") + "Limpar conversa".
- Nunca janela de chat flutuante. Lupa, botão flutuante e barra do celular só levam ao campo.
- Na home fica em painel próprio logo abaixo do banner. Páginas internas têm o painel antes do rodapé.
- A resposta reconhece o pedido antes de responder.
- Antes de desenhar, abrir a demo de referência que o Viny indicou e replicar a interação.

## Camadas de resposta

1. **Urgência**: regra fixa, no navegador e de novo no servidor. SAMU 192, CVV 188. Não passa por modelo.
2. **Catálogo aprovado** pelo cliente: instantâneo, frases montadas.
3. **IA sobre a base** (Gemini nos modelos mais baratos), só se ligada.
4. **Humano**: captura de contato com consentimento.

Intenções do catálogo ficam em arquivo de conteúdo (`conteudo.json`), não no arquivo do agente. O agente pode ser treinado com o conteúdo do próprio site.

## Regras de conteúdo

- Não diagnostica, não trata, não promete cura. Informativo clínico leva aviso.
- Preparo de exame nunca é gerado por modelo.
- **Preço nunca em número**: "a equipe informa pelo WhatsApp".
- Diz que é automático quando perguntam; isso aparece no rodapé da conversa.
- **Toda resposta leva ao formulário de WhatsApp da Win7** (`<formulário de WhatsApp da agência>`, em janela por cima da página), inclusive "oi", "obrigado", "tchau" e "não sei responder". Exceção: urgência. Nada de formulário próprio de nome + telefone dentro da conversa. Em agente novo, conferir que todo cartão tem `pedido`.
- Texto gerado por IA para o cliente publicar fica marcado como não revisado até alguém confirmar.

## Voz

- Falas fixas pré-gravadas; modelo só para o que é personalizado. Áudio só responde a quem mandou áudio.
- Vozes prontas do Gemini em pt-BR com instrução de estilo "locutora brasileira, nunca sotaque de Portugal". Nunca voz "Multilingual".
- Gemini: `maxOutputTokens` baixo corta a resposta (o modelo raciocina dentro do limite): usar 2048 ou mais. Chave só em header. Nível gratuito dá 429 em rajada e pode usar dados para treino: avisar antes de produção.
- Nome de modelo muda: conferir na documentação atual antes de fixar.

## Persona animada

- O Viny cria a imagem (ChatGPT) e os vídeos (Veo). Aqui: dizer se é possível, mandar os prompts no formato do `ROTEIRO-VEO.md` do projeto, cortar e encaixar.
- Estados da persona: parada, sorrindo, pensando, pesquisando, falando, concordando, WhatsApp, comemorando. Troca por evento.
- Lip sync: o vídeo "falando" toca só enquanto há voz, medido pelo volume do áudio no navegador. Sem serviço pago.
- Conferir o vídeo gerado quadro a quadro antes de mapear a cena (um "parada" saiu falando).
- `prefers-reduced-motion` e economia de dados: imagem parada.

## Painel

- Identidade Win7 MED.
- Métricas pelo catálogo `win7-atendimento-ia\docs\07-METRICAS.md`. Sem Clarity (os termos proíbem conteúdo de saúde): mapa de calor próprio, medição agregada, sem IP nem cookie.
- Painel com `noindex`. Senha provisória com troca no primeiro acesso.

## Infra

- Em HostGator o servidor é PHP. Node só em Cloudflare ou VPS.
- Limites por IP no servidor do assistente.
- Testes de paridade entre o motor do navegador e o do servidor.
