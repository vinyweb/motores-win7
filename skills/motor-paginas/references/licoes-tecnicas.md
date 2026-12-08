# Lições técnicas (cada uma custou tempo uma vez)

## Sumário
1. Formulário e rastreamento
2. SEO e indexação
3. Vídeo e imagem na página
4. QA
5. Deploy HostGator + Cloudflare
6. Outras hospedagens
7. Ambiente desta máquina
8. Pontos em aberto

## 1. Formulário e rastreamento

- `win7-form.js` copiado byte a byte. Os `data-cliente` e `data-form` vêm do sistema da Win7. Sem eles o lead não grava: a página vai para revisão com o formulário só abrindo o WhatsApp, e campanha só depois da integração.
- O número de WhatsApp vem do sistema (`numero_atual`); o `data-whatsapp` do HTML é reserva. Número fixo no HTML já sobrescreveu a troca feita no sistema.
- Validação: máscara `(61) 99999-9999`, DDD ≥ 11, celular com 9, honeypot. Máscara de DDI já apagou telefone.
- Conversão: evento `win7_lead` no `dataLayer`, sem página de obrigado. No GTM: gatilho de evento personalizado + tag de conversão do Google Ads com rótulo + Conversion Linker. Sem rótulo, não grava.
- GA4 no GTM e no `gtag` da página ao mesmo tempo conta em dobro. Escolher um.
- CSP: a padrão do núcleo bloqueia GTM/Ads. Liberar por `cspExtra`. Com `script-src 'self'`, bibliotecas vão para `assets/vendor`.
- Eventos de clique úteis: `clique_agendar_hero`, `clique_telefone_topo`, `clique_whatsapp_barra`, `play_video_hero`.
- Formulário fora do sistema Win7 (hospital oftalmológico): `enviar.php` grava CSV com permissão 0600 fora da pasta pública, manda e-mail com Reply-To do lead, limita 5 envios por IP a cada 10 min. Domínio com SPF `-all` e DMARC `reject` exige SPF e DKIM próprios para o subdomínio.
- Netlify Forms vem desligado em site novo (`ignore_html_forms`) e não funciona fora do Netlify.
- Não mande envio de teste real para o e-mail do cliente sem ok.

## 2. SEO e indexação

- `<title>` até 60 caracteres com serviço + cidade + UF; description 120–155; canonical; Open Graph com imagem 1200×630.
- JSON-LD pelo caso: `MedicalClinic` + `ImagingTest`, `Physician` + `FAQPage`, `Hospital`, `Course`, `VideoObject` quando há vídeo.
- `geo.region` certo (um modelo herdado levou BR-MS para uma página do DF).
- `alt` em tudo; poster com palavra-chave no nome do arquivo; `robots.txt` e `sitemap.xml`.
- Quando a página não pode aparecer no orgânico: `meta robots noindex,nofollow` + `X-Robots-Tag` no `.htaccess`, `robots.txt` **liberado** (para o Google ler o noindex), sem sitemap. O AdsBot não é afetado.
- `.htaccess`: HTML `no-cache`, imagens 30 dias, JS 1 dia. Estáticos com `?v=AAAAMMDD`.
- Subpasta em anúncio com barra final (`/toxicologico/`): sem barra o Apache redireciona por http.
- Nada de texto invisível.

## 3. Vídeo e imagem na página

- Vídeo web: H.264, 720p (ou 540p), CRF ~26, preset slow, AAC 96k, `+faststart`, alvo 3–8 MB. Toca mudo em loop com botão "Ativar som" quando é hero.
- Capa: `-ss` depois do `-i` para pegar o quadro certo.
- Cor diferente no navegador: marcar a saída como BT.601 (`smpte170m`) ou BT.709 conforme o material.
- O servidor precisa responder a `Range`, senão o Safari não toca.
- SVG do Illustrator pode sair preto com a CSP: usar o PNG oficial.
- Imagens em WebP; `max-width:100%`; lazy fora da primeira dobra.

## 4. QA

- Larguras: 320, 375, 414, 768, 1024, 1440 (mínimo 375/768/1440). `document.documentElement.scrollWidth <= innerWidth`.
- Cards lado a lado não podem vazar texto no celular.
- Console limpo; `naturalWidth > 0` em toda imagem.
- Contraste 4,5:1 em texto comum; foco visível; alvo de toque confortável.
- Formulário: 1 envio válido = 1 `win7_lead`; inválido = 0.
- `detect.mjs` do avoid-ai-design sem achados.
- Lighthouse mobile ≥ 90 é a meta.
- Playwright: `channel='msedge'` para vídeo; `wait_until="load"` em página com vídeo (nunca chega em networkidle); com CSP restrita, `evaluate` em laço em vez de `wait_for_function`; `click('text=…')` pega texto escondido, prefira seletor certo.
- O navegador do app roda a ~2 fps em segundo plano e fotografa atrasado: não serve para julgar animação.
- Limites do servidor do assistente (6 perguntas/min, 5 leads/10 min por IP) derrubam testes de aceite repetidos.

## 5. Deploy HostGator `<conta de hospedagem>` + Cloudflare

Sempre pelos scripts com token. Nunca pelo cPanel no Chrome.

1. Baixar a versão do servidor para `servidor-AAAA-MM-DD/` e comparar. Outras pessoas editam direto lá.
2. Domínio adicional → pasta `/home/<conta>/<dominio>`. O plano tem vagas limitadas de domínio adicional.
3. Enviar, extrair, apagar o zip, **chmod 0755 nas pastas e 0644 nos arquivos** (a extração deixa 0777/0666 e a hospedagem devolve 404).
4. Testar na origem: `curl --resolve <dominio>:80:<IP de origem>`. O IP é o `.26`, não o do hostname `<servidor>`.
5. Cloudflare: A `@` e `www` → `.26` com proxy; HTTPS forçado. Modo SSL: ver "Pontos em aberto".
6. Testar a URL pública com User-Agent completo (UA curto leva 406).
7. Conferir formulário e evento no endereço final.

Mais:
- Domínio novo leva 5–15 min até o Apache e o certificado responderem. Delegação no Registro.br: ~30 min; saindo do `auto.dns.br`, ~1h30 de "transição" que não é erro.
- A Cloudflare guarda 404 e HTML em cache; o token de DNS não limpa cache. Por isso o HTML é `no-cache` e os estáticos têm versão.
- A ofuscação de e-mail da Cloudflare quebra e-mail em texto: usar `<!--email_off-->`.
- Não usar `Require ip` com IPs da Cloudflare no `.htaccess`.
- `open_basedir`: copiar o núcleo para dentro de cada tenant.
- Edição pequena direto no servidor por `get_file_content`/`save_file_content` troca para CRLF (inofensivo).
- Não mexer em domínio de outra pessoa que aparecer na conta.
- Publicação idempotente: rodar duas vezes dá o mesmo resultado.

## 6. Outras hospedagens

- **Netlify**: só prévia, com `noindex`. Prévia pode ficar atrás do login da equipe (visitante leva 401). Conferir a conta do CLI.
- **Cloudflare Pages** (chef de gastronomia): `CI=1 npx wrangler pages deploy --project-name <nome> --branch main --commit-dirty=true`. Sem `CI=1` o wrangler trava no Windows.
- **Túnel cloudflared**: o quick muda de link a cada subida e pode dar 404 se pegar o `config.yml` de outro túnel. Fechar a janela mata o túnel: subir invisível por wrapper `.vbs`.
- **Wix**: o objetivo da Win7 é sair do Wix. Blog migrado leva 301 de cada post.

## 7. Ambiente desta máquina

- Heredoc grande no Bash quebra com aspas e barra invertida: escrever o script com Write e rodar.
- Automação e servidor de demo nunca abrem janela: wrapper `.vbs` janela 0.
- Em repositório compartilhado com outra sessão: `git status`, `git pull --rebase`, commit por caminho. Nunca `git add -A`.
- Servidores de prévia pelo `.claude\launch.json` (cada projeto tem sua porta).
- Antes de agir no Chrome, conferir qual navegador está conectado.
- Deploy sempre depois de mudança, **exceto** onde o Viny suspendeu (MetaX: só na cópia, sem publicar).

## 8. Pontos em aberto (decidir caso a caso, não assumir)

- **SSL na Cloudflare**: o padrão de outubro usa Flexible (a origem não tinha certificado do domínio adicional); notas de novembro usam Full com AutoSSL. Testar HTTPS na origem e escolher por zona.
- **Política de privacidade**: foi removida de uma LP em 06/10 a pedido e voltou nas páginas do robô 3. Página que coleta nome e telefone em saúde com Google Ads sem política corre risco de reprovação: avisar o Viny.
- **Bloqueio de IP** da Win7: existe nas LPs antigas, não nos tenants novos.
