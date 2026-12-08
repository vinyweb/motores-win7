# Skills e recursos que o motor une

## Skills já disponíveis

### Instaladas globalmente (chamar pela ferramenta Skill)
| Skill | Use para |
|---|---|
| `frontend-design` | Direção estética, tipografia, fugir do modelo pronto |
| `design-motion-principles` | Decidir e auditar motion (Emil Kowalski, Jakub Krehel, Jhey Tompkins) |
| `motion-design` | Tempo, easing, coreografia |
| `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`, `gsap-performance`, `gsap-react`, `gsap-frameworks` | Implementar animação |
| `artifact-design`, `artifact-diagramming`, `artifact-capabilities` | Entrega como artifact |
| `design:design-critique`, `design:accessibility-review`, `design:ux-copy`, `design:design-system`, `design:design-handoff` | Revisão e acabamento |
| `dataviz` | Gráfico em painel ou página |

### Por projeto (aparecem ao trabalhar na pasta)
- `construtor-lp`: `taste-skill`, `avoid-ai-design` (com `scripts/detect.mjs`), `cro`, `copywriting`, `web-interface-guidelines`, `frontend-design`.
- `cerebro-win7med`: `diagnostico`, `robo3`.

### Biblioteca (`Documents\Claude\biblioteca-design\skills\<nome>\SKILL.md`, ler com Read)
accessibility-review, apple-design, art-direction, avoid-ai-design, build-dashboard, charts-graphs, color-contrast, copywriting, cro, data-visualization, design-critique, design-handoff, design-standards, design-system, design-system-patterns, emil-design-eng, forms, frontend-design, hallmark (só `audit` e `study`), information-architecture, kpi-dashboard-design, navigation, plain-language, schema, taste-skill, ux-copy, web-design-guidelines, web-interface-guidelines.

### Qual carregar em cada etapa
| Etapa | Skills |
|---|---|
| Estrutura do site | information-architecture, navigation |
| Direção visual | frontend-design, art-direction, apple-design |
| Acabamento | emil-design-eng, taste-skill, avoid-ai-design |
| Texto | copywriting, ux-copy, plain-language |
| Conversão e formulário | cro, forms |
| Motion | design-motion-principles, motion-design, gsap-* |
| SEO estruturado | schema |
| Acessibilidade | accessibility-review, color-contrast |
| Painel | build-dashboard, kpi-dashboard-design, dataviz |
| Revisão final | design-critique, web-interface-guidelines, avoid-ai-design (detect) |

## Instalado e testado em 08/12/2026

Licenças conferidas na API do GitHub (campo de licença do repositório oficial).

| Recurso | Licença | Onde está | Como usar |
|---|---|---|---|
| web-quality-skills (addyosmani, commit `afa8da9`) | MIT | `Documents\Claude\biblioteca-design\skills\web-quality-*` (6 skills: audit, accessibility, best-practices, core-web-vitals, performance, seo) | Ler o `SKILL.md` com Read na etapa de conferência. Revisado: só Markdown e um script de leitura de HTML (`analyze.sh`, exige `jq`) |
| axe-core 4.14.1 | MPL-2.0 | `Documents\Claude\ferramentas-motores\qa\node_modules` | Pelo `conferir.py` abaixo |
| Lighthouse 13.7.0 + Lighthouse CI 0.16.1 | Apache-2.0 | mesma pasta | Comando abaixo |

**Conferidor de página** (capturas em 375/768/1440 por seção, rolagem horizontal, erros de console, imagens quebradas ou sem alt, axe-core):
```
python "%USERPROFILE%\Documents\Claude\ferramentas-motores\qa\conferir.py" <url> <pasta_de_saida>
```
Devolve código 1 se achar rolagem horizontal, erro de console, imagem quebrada ou violação grave do axe. Abrir as capturas e o `relatorio.json` da pasta de saída.

**Lighthouse no modo celular** (rodar dentro de `ferramentas-motores\qa`):
```
npx lighthouse <url> --quiet --chrome-flags="--headless=new" --form-factor=mobile --output=json --output-path=<arquivo.json>
```

Teste de 08/12 em uma LP de clínica de imagem já publicada: sem rolagem horizontal nas três larguras; axe apontou `label-content-name-mismatch` e um `color-contrast`; Lighthouse celular deu desempenho 58, acessibilidade 100, boas práticas 77, SEO 100 (LCP 2,9 s, CLS 0, TBT 2.460 ms). A meta de desempenho ≥ 90 ainda não é atingida pelo padrão atual: o tempo de bloqueio vem dos scripts de rastreamento.

Não instalado: coleções de componentes e demais itens do catálogo abaixo.

## Recursos gratuitos pesquisados (dezembro/2026)

Catálogo de pesquisa na web. **Nada disto está instalado.** As licenças foram lidas em páginas e resumos, não no arquivo LICENSE de cada repositório: abrir o LICENSE oficial antes de adotar e registrar a versão. Instalar só com ok do Viny; não rodar script de instalação que baixa binário sem revisar.

### Animação e efeito
| Recurso | Licença informada | Uso |
|---|---|---|
| GSAP + plugins (ScrollTrigger, SplitText, MorphSVG) | "No Charge" da GSAP (gratuita desde 2025, não é licença aberta; proíbe ferramenta concorrente de animação sem código) | Já é o padrão da casa. Uso em site de cliente é permitido |
| Lenis (darkroomengineering/lenis) | MIT | Rolagem suave com ScrollTrigger. Já usado na hospital oftalmológico. Outro site preferiu rolagem nativa |
| Motion (motiondivision/motion) | MIT | Alternativa em React/JS. Uma biblioteca de animação por página |
| lottie-web (airbnb) | MIT | Animações vetoriais em JSON; comprimir |
| Three.js | MIT | Fundo 3D só quando a página justificar, com fallback |
| Swiper | MIT | Carrossel com toque; conferir teclado e ARIA |

### Fontes, ícones, fotos
| Recurso | Licença informada | Observação |
|---|---|---|
| Google Fonts / Fontsource | OFL na maioria (cada família tem a sua) | Hospedar a fonte no próprio site (CSP e desempenho) |
| Lucide | ISC | Ícones SVG. Escolher um conjunto só |
| Tabler Icons | MIT | Alternativa |
| Font Awesome Free | CC BY 4.0 nos ícones | Manter a atribuição nos arquivos; ícone de marca é marca registrada |
| Unsplash, Pexels | Licença própria, uso comercial permitido | Só ambiência, com a regra de fotos do motor |

### QA por linha de comando
| Recurso | Licença informada | Uso |
|---|---|---|
| Playwright | Apache-2.0 | Capturas e teste de formulário (já usado) |
| axe-core | MPL-2.0 | Acessibilidade automática |
| Lighthouse CI | Apache-2.0 | Meta de Lighthouse mobile ≥ 90 |
| web-vitals | Apache-2.0 | LCP, CLS, INP em visita real |
| Pa11y | LGPL-3.0 | Complementa o axe |
| lychee | Apache-2.0 / MIT | Links quebrados (binário) |
| Nu HTML Checker (vnu) | MIT | Validar HTML (precisa de Java) |
| sharp | Apache-2.0 | WebP/AVIF em lote |
| Satori | MPL-2.0 | Imagem de compartilhamento; em HTML puro, gerar com Playwright |

### Skills de agente para avaliar
| Recurso | Licença informada | Observação |
|---|---|---|
| addyosmani/web-quality-skills | MIT | Desempenho, acessibilidade, SEO. Melhor candidata a entrar na biblioteca |
| vercel-labs/agent-skills | MIT | Sobrepõe o `web-interface-guidelines`; ver só o que for novo |
| ComposioHQ/awesome-claude-skills | Apache-2.0 na lista | Catálogo; a licença de cada skill é separada |

### Referências abertas
- schema.org (`LocalBusiness` e subtipos médicos): usar o subtipo mais específico; não garante destaque no Google.
- GOV.UK Frontend (MIT) e NHS: formulário acessível e linguagem simples. Já há cópias em `biblioteca-design\vendor\`.
- WCAG (W3C): critério de acessibilidade.

### Lacuna
Coleções de seções/componentes prontos com licença verificada não entraram nesta rodada. A biblioteca de efeitos própria (865 efeitos) cobre a maior parte.
