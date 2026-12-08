# Bases, scripts e componentes que já existem

Raiz: `%USERPROFILE%\Documents\Claude\editor-videos\`. Retrato de dezembro/2026, mapeado por leitura de cabeçalhos: confira o arquivo antes de usar.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `src\Composition.tsx` | Registro de todas as composições (`Root.tsx` só chama) |
| `src\componentes\` | Componentes comuns (legendas, gráficos de marca) |
| `src\design\marca.ts` | Tokens da oficina premium (navy `#0D1B26`, vermelho `#E30613`, amarelo `#FFD200`) |
| `src\<cliente>\` | `uniformes`, `clinica`, `armando`, `anuncio` |
| `scripts\` | Preparação, transcrição e render por cliente |
| `entrada\` | Seleções, mapeamentos, LUTs, músicas, material bruto |
| `public\<cliente>\` | Cenas cortadas, vozes, música, `config.json` |
| `ferramentas\deep-filter.exe` | DeepFilterNet |
| `whisper.cpp\` | `main.exe`, `ggml-small.bin`, `ggml-medium.bin` |
| `saidas\` | Renders |

`README.md` é o do template: a documentação real está nesta skill e nas memórias dos projetos.

## Composições

| Id | Tamanho | Uso |
|---|---|---|
| MarcaA, MarcaB, MarcaC… | 1920×1080, 30 fps | Fala para câmera em 9 blocos + cartela |
| Uniformes | 1920×1080 | 8 cenas de WhatsApp + cartela |
| Apresentador | 1920×1080 | 8 cenas do Veo, legendas, rótulos, CTA |
| ClinicaAftermovie | 1080×1920 | 67 s com b-roll no ritmo |
| ClinicaDepo-01…17, ClinicaCompilado | 1080×1920 | Depoimentos |
| ClinicaTour, Teaser, Detalhes, Especialidades, Obrigado | 1080×1920 | Peças por configuração (`FILMES` em `Filme.tsx`) |
| Anuncio-<área>-<a/b>-<9x16/1x1> | 1080×1920 e 1080×1080 | Criativos de anúncio |

`OficinaPremium` está registrada sem mídia em `public\`: falha ao abrir.

## Componentes reaproveitáveis

**Legendas**
- `src\componentes\Legendas.tsx` (TikTok): mescla BPE, `createTikTokStyleCaptions` a 900 ms, até 3 palavras, ativa em amarelo com `scale(1.08)`, Montserrat 800/900 itálica caixa alta 72 px, contorno navy, margem inferior 120 px (sobe no CTA), entrada com mola 0,82 → 1.
- `src\clinica\Depoimento.tsx`: paginação por 22 caracteres / 4 palavras / pontuação / pausa > 650 ms; palavras não ditas a 40% de opacidade, entrada com desfoque 6 px → 0; destaques em Cormorant Garamond itálica.
- `src\apresentador\VideoApresentador.tsx`: Manrope 46 px, base da tela, ativa na cor da marca, futuras a 62%.
- `src\anuncio\VideoAnuncio.tsx`: Barlow Condensed 96 px (9:16) ou 80 px (1:1), grupos de 3 palavras.

**Marca e chamadas**: `Watermark` (chip com logo), `BadgeGarantia`, `BotaoCTA`, `BotaoZap` (verde WhatsApp), `CartelaFinal`, `CartelaUniformes`, `CartelaDepo`, `LogoBrilho`, `SeloData`. Rótulo + título com barra (no apresentador) faz o papel de lower third; não há componente genérico com esse nome.

**Transições e textura**: `VarreduraMarca` (barras nas cores da marca, 12 quadros), `VarreduraPB`, `Flash`, `VarreduraFolha`, `LuzQuente`; entradas do `Filme.tsx`: `preto | dissolve | luz | flash | zoom | folha | corte`; `CenaComZoom` (Ken Burns 1 → 1,06), `Grao`, `Bokeh`, `LinhaOuro`. `Vinheta` existe mas não vai sobre depoimento.

Ao criar componente novo que sirva a mais de um cliente, coloque em `src\componentes\` com as cores por parâmetro.

## Scripts

| Script | Faz |
|---|---|
| `instalar-whisper.mjs`, `baixar-modelo-small.mjs` | Instalam whisper.cpp e modelos |
| `mapear-cenas.mjs`, `mapear-uniformes.mjs` | Duração + transcrição rápida de cada clipe → mapeamento |
| `preparar-video.mjs <marca>` | Pipeline de fala para câmera: transcreve, corta por silêncio, HDR→SDR, loudnorm, legendas → `public\<marca>\config.json` |
| `preparar-uniformes.mjs` | Idem para clipes de WhatsApp (ruído, rotação) |
| `ajustar-legendas-uniformes.mjs` | Limita o fim de cada legenda à cena |
| `clinica-lut.py` | Gera LUT Log → Rec.709 |
| `clinica-broll.mjs` | Corta b-roll, aplica LUT, câmera lenta |
| `clinica-regioes.py` | Decupagem v2 por fala |
| `clinica-depoimentos.mjs` | Corte, LUT, voz, alinhamento do texto corrigido |
| `clinica-legendas.py` | Realinha legenda no corte final |
| `clinica-ouvir.sh`, `clinica-palavras.py`, `clinica-mapa-fala.py` | Conferência por transcrição de trechos |
| `clinica-narracao.py` | Narração edge-tts com tempo por palavra |
| `clinica-compilado.mjs` | Monta compilado a partir de frases escolhidas |
| `clinica-recorte.py` | Pessoa com alfa (efeito vetado; manter só como ferramenta) |
| `clinica-render-*.sh` | Lotes de render + loudnorm |
| `apresentador-transcrever.py`, `apresentador-preparar.sh` | faster-whisper por palavra; amplia, desfoca, trata voz |
| `anuncio-transcrever.mjs`, `anuncio-preparar.py`, `anuncio-render.sh`, `anuncio-upload.sh` | Narração alinhada ao roteiro, b-roll no tempo das frases, 2 formatos, cópia < 10 MB |

## Esquemas de dados

**Seleção de cenas** (`entrada\selecao-<tema>.json`)
```json
{
  "marca": "Marca A",
  "titulo": "…",
  "cenas": [
    { "id": "bloco-1-abertura", "arquivo": "IMG_2629.MOV" },
    { "id": "bloco-3-agravamento", "arquivo": "IMG_2643.MOV", "zoomExtra": 1.5, "origemZoom": "50% 18%" }
  ],
  "correcoes": [["LTFT", "DTF têxtil"]]
}
```

**Config gerada** (`public\<marca>\config.json`): `{marca, titulo, cenas: [{id, arquivo, duracaoSeg, legendas: [{text, startMs, endMs}], zoomExtra?, origemZoom?}], musica}`.

**Depoimentos** (`entrada\clinica\depoimentos.json`)
```json
{
  "depoimentos": [
    { "id": "d01-…", "arq": "161730", "nome": "…", "papel": "…", "abertura": "…",
      "segs": [[2.4, 32.7, "texto corrigido do trecho"]], "cor": "filtro opcional" }
  ]
}
```
`segs` = `[início_s, fim_s, texto]` no áudio original.

## Outros projetos de vídeo

| Pasta (em `Documents\Claude\`) | O que tem |
|---|---|
| `escola-videos\` | Projeto Remotion próprio; `data\voz.py` (edge-tts Francisca com tempo por palavra), `scripts\stills.mjs` |
| `escola-vozes\` | Narrações prontas (Francisca e Antonio) |
| `criativos-anuncio\videos\` | `roteiros.json`, `broll.py` (Pexels), `receptor.py` (recebe o WAV do AI Studio em 127.0.0.1) |
| `Musicas\` | Trilhas sazonais: Festa junina, Natal, Páscoa |
| `Documents\videos-v2\` | Produto de cortes (Next + workers no Mac Mini): editor, karaokê em Remotion, b-roll Pexels, brand kit. Ver memórias `project_videos_v2_remotion_editor_ia` e `feedback_videos_v2_fases8_9_10` |

## Trilhas já usadas (Pixabay, uso comercial livre)
- "Motivation Sport Rock Trailer" (AlexGrohl) — oficina
- "Upbeat Funk" (SigmaMusicArt) — uniformes
- "Luxury Life" — aftermovie de clínica
- `corporate-elegant-518079` — institucional médico

Anote autor e origem de toda trilha nova junto do arquivo.
