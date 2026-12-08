# Pipeline e receitas (ffmpeg, transcrição, render)

Filtros copiados dos scripts do `editor-videos`. São pontos de partida que funcionaram; ajuste ao material e ouça o resultado.

## Sumário
1. Inspeção
2. Cor
3. Voz
4. Silêncio e decupagem
5. Transcrição e legenda
6. Narração
7. Esconder e recortar
8. Render e finalização
9. Vídeo para página
10. Armadilhas

## 1. Inspeção
- `ffprobe -v error -show_streams -show_format <arquivo>`
- Quadro cru: `ffmpeg -ss 2 -i <arquivo> -frames:v 1 quadro.jpg` e abrir a imagem. A rotação por metadado só aparece assim.
- Duplicatas "(1).MOV" costumam ser cópias idênticas.

## 2. Cor

**iPhone HDR (HLG / Dolby Vision) → SDR Rec.709**
```
zscale=transfer=linear:npl=100,format=gbrpf32le,zscale=primaries=bt709,tonemap=tonemap=hable:desat=0,zscale=transfer=bt709:matrix=bt709:range=tv,format=yuv420p,scale=1920:1080,fps=30
```

**Samsung Log BT.2020 → Rec.709 com LUT 3D**
```
scale=in_color_matrix=bt2020:in_range=tv:out_range=full,format=gbrp16le,lut3d=entrada/clinica/clinica-709.cube,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p
```
A LUT foi gerada por `scripts/clinica-lut.py` (curva tipo S-Log3 + matriz 2020→709 + ACES; exposição −0,3, saturação 0,97, calor −0,3). Sem LUT oficial do fabricante, gerar uma e conferir em pele e branco.

**Câmera lenta** (só material de 120 fps): `setpts=2.5*PTS`.

**Correção pontual**: campo `cor` por clipe (filtro ffmpeg depois da LUT) para tomada estourada.

## 3. Voz

**Limpeza por IA**: `ferramentas\deep-filter.exe -D -a 25 -o <pasta_saida> <arquivo>`. Atenuação 25; com 60 a fala baixa some.

**Depoimento (depois do DeepFilterNet)**
```
highpass=f=90,equalizer=f=180:t=q:w=1:g=-1.5,equalizer=f=400:t=q:w=1:g=-3,equalizer=f=1200:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.2:g=4,highshelf=f=9000:g=1,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=100:makeup=2,loudnorm=I=-17:TP=-1.5:LRA=9,pan=stereo|c0=c0|c1=c0
```
O corte em 400 Hz tira o som "de caixa".

**Voz de apresentador de IA (Veo)**
```
pan=mono|c0=0.5*c0+0.5*c1,highpass=f=75,equalizer=f=170:t=q:w=1:g=1.5,equalizer=f=3100:t=q:w=1.4:g=-3,equalizer=f=6500:t=q:w=2:g=-1.5,deesser=i=0.35,lowpass=f=13500,acompressor=threshold=-20dB:ratio=2.2:attack=12:release=160:makeup=1.5,loudnorm=I=-16:TP=-1.5:LRA=7
```
Com `afade` curto de entrada e saída em cada cena.

**Clipe ruidoso (WhatsApp)**: `highpass=f=80,afftdn=nr=14:nf=-30,loudnorm=I=-16:TP=-1.5:LRA=11`

**Narração TTS**: `highpass=f=70,equalizer=f=220:t=q:w=1:g=2,equalizer=f=5000:t=q:w=1.2:g=1.5,loudnorm=I=-16:TP=-1.5`

**Só para transcrever**: `pan=mono|c0=0.5*c0+0.5*c1,highpass=f=80,afftdn=nr=12:nf=-35,loudnorm=I=-18`

**Alvos**: voz −16 LUFS (depoimento −17); saída final −14 LUFS para rede; filme com trilha −15 (`loudnorm=I=-15:TP=-1.5:LRA=11`). Vídeo com piano precisa do loudnorm depois do render.

**Música sob voz**: volume 0,03 a 0,14 na composição.

## 4. Silêncio e decupagem

| Material | Filtro |
|---|---|
| Fala para câmera limpa | `silencedetect=noise=-25dB:d=0.3` |
| Clipe ruidoso | `silencedetect=noise=-30dB:d=0.3` |
| Voz já limpa (depoimento) | `silencedetect=noise=-42dB:d=0.3` |
| Mapa de fala | `silencedetect=noise=-38dB:d=0.25` |

Depoimento (decupagem v2, a que foi aprovada):
1. DeepFilterNet na voz.
2. Regiões de fala por silêncio na voz limpa.
3. Silêncio acima de 0,30 s sai; pausa encurtada para ~0,16 s; respiro de 0,40 s entre regiões coladas.
4. Transcrever só as regiões; ouvir trechos para conferir.
5. Realinhar a legenda no corte final.

## 5. Transcrição e legenda

- whisper.cpp 1.5.5 em `editor-videos\whisper.cpp` (modelos `ggml-small.bin` para mapear, `ggml-medium.bin` para legenda, na raiz da pasta).
- faster-whisper `large-v3-turbo` (CPU, int8) com tempo por palavra: usado no clínica de proctologia.
- Tokens BPE: token sem espaço inicial é continuação da palavra anterior. Mesclar antes de paginar, e não usar `trim()` no texto do token (perde o marcador). Sem isso sai "autom ó vel".
- Alucinações em rabo ruidoso ("[silêncio]", "[SOM…]"): mesclar e descartar tudo a partir do primeiro token com colchete.
- A primeira palavra vem em 0 s mesmo com silêncio no início: achar o início real por silencedetect.
- O fim da última palavra estica pelo silêncio: limitar pelo fim real da fala.
- Pares de correção por cliente no arquivo de seleção (`"correcoes": [["LTFT","DTF têxtil"]]`).
- Narração com roteiro conhecido: alinhar as palavras transcritas ao texto exato do roteiro (distância de edição por palavra) em vez de confiar na transcrição.
- Paginação: `createTikTokStyleCaptions` com `combineTokensWithinMilliseconds: 900`; ou regra própria (até ~22 caracteres ou 4 palavras, quebra em pontuação ou pausa acima de 650 ms).

## 6. Narração

- edge-tts: voz `pt-BR-FranciscaNeural`, `rate` de `+0%` a `+4%`, `boundary="WordBoundary"` para tempo por palavra. Masculina: `pt-BR-AntonioNeural`.
- Gemini (AI Studio): vozes prontas com instrução de estilo brasileira. O áudio foi gerado fora do código e entra como WAV.
- Nunca voz "Multilingual".

## 7. Esconder e recortar

**Desfoque de área fixa**
```
split[a][b];[b]crop=150:205:232:300,gblur=sigma=14[c];[a][c]overlay=232:300
```
Para ficar natural, máscara esfumada e caixas por cena.

**Zoom para tirar algo do quadro**: `zoomExtra: 1.5`, `origemZoom: "50% 18%"` na cena.

**Pessoa com alfa** (rembg `u2net_human_seg` → WebM VP9 `yuva420p`): existe em `clinica-recorte.py`, mas o efeito de texto atrás da pessoa foi vetado. Usar só se pedirem outra coisa que precise de recorte.

## 8. Render e finalização

- `npx remotion render <Comp> <saida.mp4> --concurrency=1` (h264; `--crf=16` a `18` nos lotes).
- Nada de Whisper rodando junto.
- Loudnorm final no arquivo renderizado.
- Upload de anúncio: cópia em 2 passes abaixo de 9,5 MB (`anuncio-upload.sh`).
- `remotion.config.ts`: `setVideoImageFormat("jpeg")`, `setOverwriteOutput(true)`, Rspack e Tailwind ligados.

## 9. Vídeo para página

- H.264, 720p (ou 540p), CRF ~26, preset slow, AAC 96k, `-movflags +faststart`, alvo 3–8 MB.
- Capa em WebP: `-ss` depois do `-i`.
- Cor diferente no navegador: marcar a matriz de cor da saída.
- Toca mudo em loop com botão "Ativar som".

## 10. Armadilhas

| Sintoma | Causa | Saída |
|---|---|---|
| "No frame found" no render | Extração concorrente | `--concurrency=1` |
| "No frame found" no fim do clipe | Duração do container maior que a do vídeo | `duracaoSeg` = stream de vídeo − 0,05 s |
| Cor lavada | HDR sem tonemap ou Log sem LUT | Cadeias da seção 2 |
| Vídeo deitado | Rotação por metadado | Conferir no quadro cru |
| Legenda adiantada ou atrasada | Tempo do Whisper no arquivo inteiro | Retranscrever o corte final |
| Palavra partida na legenda | Tokens BPE não mesclados | Mesclar antes de paginar |
| JSON de transcrição trocado | Duas transcrições em paralelo | Uma por vez |
| Sotaque de Portugal na voz | Voz multilíngue | Voz pt-BR nativa |
| Depoimento "apagado" | Véu escuro ou vinheta | Tirar |
| Disco cheio | Transcode do material inteiro | Só os cortes |
| Composição registrada sem mídia | Pasta `public\<x>` ausente | Conferir antes de abrir o estúdio |
