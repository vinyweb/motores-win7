# Assistente de IA na página (padrão da casa)

Cada cliente tem a sua persona, com nome proprio. O nome é aprovado pelo Viny.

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
