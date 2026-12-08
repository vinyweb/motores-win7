# Bases e ferramentas que já existem

Tudo sob `%USERPROFILE%\Documents\Claude\` salvo indicação. Confira que o arquivo existe antes de usar ou recomendar: esta lista é um retrato de dezembro/2026 e veio de notas de projeto, não de uma varredura arquivo a arquivo.

## Padrão de LP Win7 (`construtor-lp\`)

| Caminho | Para que serve |
|---|---|
| `PADRAO-LP-WIN7.md` | Documento-mestre: anatomia, tokens, formulário, GTM, SEO, exceções, QA, deploy, super prompt (seção 16) |
| `clientes\clinica-imagem\publicado-v6\` | Base aprovada de LP nova (HTML, assets, `.htaccess`) |
| `templates\_comum\win7-form.js` | Formulário nativo. Copiar byte a byte, não editar |
| `templates\_comum\gtm\gtm-win7-lead.json` | Container GTM importável com o evento `win7_lead` |
| `clientes\clinica-imagem\seo\aplicar_seo.py` | Aplica title, description, JSON-LD, sitemap a partir de uma lista de palavras |
| `scripts\qa_screens.py`, `scripts\qa_movimento.py` | Capturas de QA; QA de animação |
| `scripts\gerar_logo.py` | Logo com texto em curvas |
| `scripts\cpanel.py` | cPanel por token: teste, dominios, listar, enviar, baixar, `uapi()`/`api2()` |
| `scripts\cloudflare.py` | DNS por token: teste, zonas, dns, apontar, desligar, limpar-cache |
| `.claude\skills\` | frontend-design, taste-skill, cro, copywriting, web-interface-guidelines, avoid-ai-design |
| `docs\ANALISE-PADRAO-WIN7.md` | Anatomia tirada dos prints originais |

Atenção: `templates\padrao-exame\render.mjs` está desatualizado em relação ao que foi para o servidor. A base é o `publicado-v6`.

Não executar: `impeccable` (baixa binário) e o `install.sh` do web-interface-guidelines em `vendor\`.

## Cérebro Win7 Med (`cerebro-win7med\`)

| Caminho | Para que serve |
|---|---|
| `AGENTS.md` | Norma do repositório, ritual de sessão |
| `.claude\skills\diagnostico`, `.claude\skills\robo3` | Motor 1 (diagnóstico) e Robô 3 (pós-reunião → ficha, copy, páginas, prévia) |
| `motor2-execucao\elegante\segmentos.json` | Perfis visuais por segmento |
| `motor2-execucao\elegante\lp-elegante.js` | Motor da página no layout elegante |
| `motor2-execucao\scripts\robo3.mjs` | Execução do robô 3 |
| `servidor\win7-form.js` | Cópia do formulário usada pelo robô (o teste confere o tamanho) |

Prévias do robô em `<domínio de prévias>/<id>/`. Layout elegante: republicar pelos três passos do ESTADO.md do cliente, não por `publicar --previa` (volta ao layout padrão).

## Núcleo de LPs inteligentes (`lps-inteligentes\`)

Um núcleo, vários tenants (clínica de audiologia, fonoaudióloga, clínica de proctologia, dentista 24h).

| Caminho | Para que serve |
|---|---|
| `nucleo\LEIA-ME.md`, `ESTADO.md` | Como o núcleo funciona |
| `nucleo\site-comum\` | Motor de regras, assistente, páginas, `base.css` |
| `nucleo\php\api\` | Servidor PHP único |
| `nucleo\ferramentas\montar-tenant.mjs` | Monta o tenant |
| `nucleo\testes\` | Testes do motor, paridade PHP × navegador, API |
| `inteligentes\<slug>\` | Tenant: `agente.json`, `conteudo.json`, `site.json`, `tema.css`, `midia\`, `deploy.json` |
| `publicar\publicar.py <slug>` | Publica no cPanel (`--simular`) |
| `publicar\previas-temporarias.py <slug>` | Prévia temporária |
| `publicar\backups-dns\` | Backup dos registros antes de trocar DNS |

Tenant novo: copiar a pasta de um tenant do mesmo tipo, trocar os seis arquivos, rodar os testes, publicar prévia. Se a página usa GTM com Ads, incluir `cspExtra` no `deploy.json` (a CSP padrão bloqueia).

Pastas de cliente relacionadas: `lp-dentista\` (dentista 24h; `ferramentas\gerar_lagosul.py`), `lp-proctologia\` (clínica de proctologia).

## Sites inteligentes

| Projeto | Pasta | O que reaproveitar |
|---|---|---|
| Site de hospital com assistente | `site-hospital\` | `design\build.py` (gera páginas de `design\src`), `design\DESIGN.md`, `design\site\assets\assistente.mjs`, vídeos da persona em `design\persona-animada\veo\` |
| Motor do assistente | `win7-atendimento-ia\` | `integracao\00-LEIA-PRIMEIRO.md`, `docs\07-METRICAS.md` (catálogo do painel), `demo\reiniciar-servidor.vbs` |
| laboratório com assistente | `laboratorio-atendimento-ia\` | Servidor em PHP para HostGator, `servidor\ferramentas\publicar-hostgator.py`, logos Win7 MED em `servidor\publico\img\` |
| Consulta Win7 | `consulta-win7med\` | `deploy\publicar.py enviar` (pasta versionada), recepção em vídeo |
| Site Win7 MED | ver memória `project_site_win7med` | PHP no `<conta de hospedagem>`, no ar em <domínio provisório> |
| Site win7.ai | `site-win7ai\` | Home cinematográfica + páginas LGPD |
| escola de saúde | `escola-atendimento-ia\` | `ferramentas\publicar_escola.py` |
| chef de gastronomia | `lp-gastronomia\` | Cloudflare Pages + D1 + painel de gestão; `CI=1 npx wrangler pages deploy` |

## Páginas autorais

| Projeto | Pasta | Padrão |
|---|---|---|
| escola bilíngue | `lp-escola\` | HTML único, `template.html` com tokens + `assets\`, base64 embutido |
| hospital oftalmológico | `construtor-lp\clientes\hospital-especializacao\` | `template.html` → `montar.py` → `publicado\`; `publicar_rh.py` idempotente; `enviar.php` grava CSV fora da pasta pública e manda e-mail |
| Laboratório de análises | `construtor-lp\clientes\laboratorio-analises\` | `montar_v4.py`; segunda página em subpasta com formulário próprio |

## Biblioteca de design (`biblioteca-design\`)

28 skills em `skills\`, referências NHS, GOV.UK e W3C em `vendor\`, `LEIA-ME.md` com as 24 regras anti-IA. Nada instalado em `~/.claude`: leia o `SKILL.md` de cada uma quando precisar.

## Logos da casa

- Win7 MED: `<pasta de marca>\logo-win7-med.png`; paleta petróleo `#165F7D` (forte `#0B3F57`), azul `#1F7CAF`, e as cores do 7: `#F9BF1C`, `#E83B3B`, `#27A850`, `#2E7BBF`; fonte Outfit.

## Contas e hospedagem

- HostGator cPanel `<conta de hospedagem>` (plano Landing Pages): sem SSH, sem Node. Por token via scripts.
- Cloudflare da Win7 por token (DNS). Criar zona nova ainda exige o painel.
- Netlify: duas contas no CLI (ver memória `reference_netlify_contas`); conferir a conta antes do deploy. Só para prévia.
- Segredos ficam em `.segredos\` de cada projeto. Nunca copiar segredo para chat, skill ou git.

## Campo de pergunta (toda LP, desde 08/12/2026)
- Pronto para copiar: `assets/campo-pergunta/exemplo.html` deste motor (com `LEIA-ME.md`).
- Origem da versão sem servidor (catálogo na página): `cerebro-win7med/motor2-execucao/motor/lp-elegante.js` + `elegante/tema.html` (ADR-011 do Cérebro). É a referência para copiar em LP autoral ou do padrão Win7.
- Regra escrita no padrão: `construtor-lp/PADRAO-LP-WIN7.md`, seção 20.
- Versão completa (persona, painel, IA e voz opcionais): `lps-inteligentes/nucleo`.
