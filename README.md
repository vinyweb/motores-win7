# Motores Win7

Dois motores gráficos para o Claude Code, em forma de skills:

- **motor-paginas** — criação de landing pages, sites e páginas com assistente de IA.
- **motor-videos** — criação e edição de vídeo por código (Remotion + ffmpeg + Whisper), com motion graphics, legendas, cor, voz e trilha.

Cada motor é um caminho de trabalho em passos, com referências que o Claude lê quando precisa: preferências de aprovação, lições técnicas, bases reaproveitáveis, regras legais e catálogo de recursos gratuitos.

## Estrutura

```
skills/
  motor-paginas/   SKILL.md + references/
  motor-videos/    SKILL.md + references/
ferramentas/
  qa/              conferir.py (capturas + axe-core) e Lighthouse
  video/           lista de pacotes Python (auto-editor, librosa, WhisperX, Demucs)
```

## Instalação

### 1. Skills
Copie as duas pastas para a pasta de skills do usuário:

```powershell
Copy-Item -Recurse skills\motor-paginas, skills\motor-videos "$env:USERPROFILE\.claude\skills\"
```

Abra uma sessão nova do Claude Code: `motor-paginas` e `motor-videos` aparecem na lista de skills e entram sozinhas quando o pedido é de página ou de vídeo.

### 2. Ferramentas de conferência de página
Requer Node 20+, Python 3.12 com `playwright` e o Microsoft Edge.

```powershell
cd ferramentas\qa
npm ci
pip install playwright
python conferir.py https://exemplo.com.br saida
npx lighthouse https://exemplo.com.br --quiet --chrome-flags="--headless=new" --form-factor=mobile --output=json --output-path=lh.json
```

### 3. Ferramentas de vídeo
Requer Python 3.12 e ffmpeg no PATH. Ocupa cerca de 2,5 GB.

```powershell
cd ferramentas\video
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
```

`requirements-travado.txt` traz as versões exatas do ambiente testado em 08/12/2026.

### 4. Ajuste de caminhos
As referências citam caminhos da máquina de origem (`C:\Users\...\Documents\Claude\...`) e projetos que não fazem parte deste repositório. Em outra máquina, troque os caminhos em `references/bases-*.md` e `references/skills-e-recursos.md` pelos seus.

## Licenças de terceiros

Este repositório não inclui código de terceiros. As ferramentas são instaladas pelos gerenciadores de pacote, cada uma com a sua licença:

| Ferramenta | Licença |
|---|---|
| axe-core | MPL-2.0 |
| Lighthouse, Lighthouse CI, Playwright | Apache-2.0 |
| auto-editor | Unlicense |
| librosa | ISC |
| WhisperX | BSD-2-Clause |
| Demucs (adefossez) | MIT |
| Remotion | Licença própria: gratuita para indivíduo e equipe pequena; confira em remotion.dev/docs/license |
| GSAP | Licença própria gratuita; confira em gsap.com |

Os catálogos dentro de cada motor listam mais recursos pesquisados, com a observação de quais tiveram a licença conferida.
