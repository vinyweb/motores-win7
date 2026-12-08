---
name: motor-videos
description: Motor gráfico de criação e edição de vídeos da Win7 por código — Remotion + ffmpeg + Whisper, com motion graphics, motion design, legendas palavra a palavra, tratamento de cor (HDR, Log, LUT), limpeza de voz, narração, trilha e b-roll. Reúne o que foi aprendido nos vídeos já entregues (oficina premium, confecção de uniformes, clínica integrada, clínica de proctologia, clínica de saúde, escola de saúde, videos-v2) e orquestra as skills do Remotion e de motion já instaladas. Use SEMPRE que o pedido envolver editar, cortar, decupar, montar, legendar, renderizar ou revisar vídeo; Reels, Stories, criativo em vídeo para anúncio, depoimento, institucional, aftermovie, teaser; motion graphic, animação de logo, cartela, lower third, CTA animado; narração, voz, música, trilha, áudio de vídeo; ou preparar vídeo para página — mesmo que o Viny não diga "motor" nem "Remotion". Não use para motion de página web (isso é motor-paginas).
---

# Motor de Vídeos

Os vídeos que o Viny aprovou seguiram o mesmo caminho: olhar o material de verdade, decupar pela fala, tratar cor e voz antes de montar, legendar com o texto conferido, motion discreto com a identidade do cliente e conferir o resultado quadro a quadro e de ouvido. Os reprovados pularam uma dessas etapas (legenda com erro do Whisper, depoimento com careta e contagem, piano alto e melancólico, voz com sotaque de Portugal, efeito que apagava a pessoa).

Tudo em português do Brasil.

## Onde se trabalha

Projeto: `%USERPROFILE%\Documents\Claude\editor-videos` (Remotion 4.0.530, React 19, Tailwind 4, `@remotion/captions`, `@remotion/transitions`, `@remotion/google-fonts`, `@remotion/install-whisper-cpp`). Estúdio: entrada `remotion-studio` do `.claude\launch.json` (porta 3123), aberto com `preview_start`, nunca por Bash.

Cada cliente tem pasta em `src\<cliente>\`, scripts `scripts\<cliente>-*`, material em `entrada\<cliente>\` e mídia pronta em `public\<cliente>\`. Saídas em `saidas\` ou na pasta do cliente (`Desktop\Clientes\<nome>\...\Edicao`).

Mapa de scripts, componentes e esquemas: `references/bases-e-componentes.md`. Confira que o arquivo existe antes de usar.

## Antes de começar: que vídeo é?

| Tipo | Formato | Referência pronta |
|---|---|---|
| Fala para a câmera com roteiro em blocos | 16:9 ou 9:16, ~60 s | oficina premium (`FalaParaCameraVideo`), confecção de uniformes |
| Depoimento | 9:16 | `src\clinica\Depoimento.tsx` (decupagem v2) |
| Aftermovie / teaser / tour com b-roll | 9:16 | `src\clinica\Filme.tsx` (peças por configuração) |
| Apresentador de IA (cenas do Veo) | 16:9 | `src\apresentador\VideoApresentador.tsx` |
| Criativo de anúncio com narração + b-roll | 9:16 e 1:1 | `src\anuncio\VideoAnuncio.tsx` |
| Vídeo explicativo com narração e telas | 16:9 | `escola-videos\` |
| Vídeo para hero de página | 720p leve | receita em `references/pipeline-e-receitas.md` |

Peça nova de um cliente que já tem pasta: reaproveite marca, LUT e componentes dele.

## O caminho, em oito passos

### 1. Ler roteiro e documentos do cliente
Roteiro, regras de copy, RT, palavras vetadas. Em saúde vale a trava do RQE (sem RQE, nada de "especialista" nem nome de especialidade como título) também na legenda, na cartela e na narração. O roteiro é aprovado antes de produzir.

### 2. Olhar o material de verdade
- `ffprobe` em tudo: resolução, fps, codec, espaço de cor, áudio (há clipes sem áudio).
- **Extrair um quadro cru de cada clipe** e abrir. Vídeo de WhatsApp tem rotação por metadado (o ffprobe diz 480×848 e a imagem é 848×480). É no quadro que se vê o carro de outra marca ao fundo, o folheto de outra cliente na mesa, o jaleco com outro nome.
- Disco: o C: fica com poucos GB livres. Trabalhe com cortes; nunca transcodifique o material inteiro.

### 3. Decupar pela fala
- Transcreva com tempo por palavra (whisper.cpp medium, ou faster-whisper `large-v3-turbo` na CPU).
- Corte só onde há fala. Em depoimento: limpe a voz primeiro, detecte silêncio **na voz limpa**, tire silêncio acima de ~0,3 s, deixe um respiro curto. Isso tira caretas e contagens ("um, dois, três") que o Viny reprovou.
- Não confie no tempo do Whisper no arquivo inteiro (erra até 3 s) nem no fim da última palavra (estica pelo silêncio). Realinhe a legenda no corte final.

### 4. Tratar a imagem
- iPhone HDR (HLG/Dolby Vision): cadeia zscale + tonemap hable → bt709, senão a cor sai lavada.
- Câmera em Log (Samsung, etc.): LUT 3D. Sem LUT oficial, gerar uma (`clinica-lut.py`).
- Sempre `fps` constante (CFR) no transcode.
- Câmera lenta só em material de 120 fps.
- Elemento estranho na cena: `zoomExtra` com origem para esconder, ou desfoque com máscara esfumada.

### 5. Tratar o som
- Voz: DeepFilterNet (`ferramentas\deep-filter.exe`, atenuação 25; 60 apaga fala baixa) → EQ → de-esser → compressor leve → loudnorm.
- Voz de IA que soa robótica ou "de caixa": EQ corrigindo a região de 400 Hz e 3 kHz.
- Alvos: voz em −16 LUFS; saída final **−14 LUFS** para rede social (−15 em filme com trilha).
- Música: discreta e que combine com o tema. Sob voz fica bem baixa (0,03 a 0,14). Em vídeo médico de captação: leve e positiva; piano melancólico foi reprovado. Não repetir a mesma trilha em peças da mesma entrega. Só trilha de uso comercial livre, com a origem anotada.

### 6. Montar no Remotion
Carregue `remotion:remotion-best-practices` (roteia para as demais skills do Remotion) antes de escrever composição. Para decidir o movimento: `motion-design` e `design-motion-principles`.

- Identidade do cliente em um arquivo de marca (`marca.ts`): cores e fontes tiradas da logo real.
- Legenda palavra a palavra com a palavra ativa destacada; texto **auditado** antes do render (o Whisper troca nome de marca e alucina "[silêncio]").
- Motion suave: entradas com mola, transição curta entre cenas, Ken Burns leve. Logo com presença, CTA claro, cartela final com logo.
- O que o Viny não quer: texto atrás da pessoa, véu escuro ou vinheta sobre depoimento ("parecia apagado"), efeito que chama mais atenção que a fala.
- `duracaoSeg` de cada clipe = duração do stream de **vídeo** menos 0,05 s.

Padrões de legenda e componentes prontos: `references/bases-e-componentes.md`. O que foi aprovado e reprovado: `references/preferencias-viny.md`.

### 7. Renderizar
- `npx remotion render <Comp> <saida.mp4> --concurrency=1`. Nesta máquina a concorrência alta falha com "No frame found"; 1 é o valor seguro (2 foi usado em lotes da clínica integrada).
- Nunca renderizar junto com Whisper. Nunca duas transcrições do `@remotion/install-whisper-cpp` em paralelo.
- Render longo em segundo plano.
- Depois do render: loudnorm final e, para upload em anúncio, cópia abaixo de 10 MB.

### 8. Conferir e entregar
Nunca peça ao Viny para conferir: confira e mostre.
- Extraia quadros em vários pontos (início, cada troca de cena, CTA, cartela) e abra.
- Leia a legenda inteira contra o roteiro.
- Meça o loudness final. Confira começo e fim (sem quadro preto, sem corte de fala).
- Entregue o arquivo na pasta do cliente e diga o caminho. Versão nova não apaga a aprovada.

## Narração e persona

- Voz pt-BR: edge-tts `pt-BR-FranciscaNeural` (com tempo por palavra) ou vozes prontas do Gemini com instrução "locutora brasileira, nunca sotaque de Portugal". Nunca voz "Multilingual": escorrega para Portugal/espanhol.
- Voice Design e serviços pagos: não configurar sem o Viny.
- Persona/avatar e cenas de IA: o Viny cria a imagem (ChatGPT) e os vídeos (Veo). Aqui se mandam os prompts, depois se corta, trata e encaixa. Lip sync pelo método do vídeo falando, sem serviço pago.

## Regras que valem sempre

- Nada inventado (número, depoimento, selo). Grafia de nomes confirmada (nome de pessoa conferido letra a letra).
- Material de um cliente não aparece no vídeo de outro.
- Subagente com modelo declarado (Haiku pesquisa, Sonnet mecânico, Opus construção).
- Automação sem janela visível.
- Uma entrega completa e testável por vez, em vez de infraestrutura empilhada.
- Licença do Remotion: gratuita para indivíduo e equipe pequena; ver `references/skills-e-recursos.md` antes de mudar de versão ou escalar.

## Referências

| Arquivo | Quando ler |
|---|---|
| `references/preferencias-viny.md` | Antes de definir estilo, legenda, trilha e motion |
| `references/pipeline-e-receitas.md` | Filtros ffmpeg exatos, transcrição, limiares, armadilhas |
| `references/bases-e-componentes.md` | Scripts, composições, componentes e esquemas de dados que já existem |
| `references/skills-e-recursos.md` | Skills a carregar e catálogo de recursos gratuitos (templates, áudio, acervos) |
