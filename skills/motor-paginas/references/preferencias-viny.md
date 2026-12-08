# Preferências do Viny: o que foi aprovado e o que foi reprovado

Cada item vem de um projeto real. O motivo está junto para dar critério em casos novos.

## Estrutura e layout

- **Ordem da LP**: banner → depoimentos → logos → localização. A primeira versão da oficina de lanternagem encheu a página de seções criativas e empurrou os depoimentos para baixo; o valor estava no visual por segmento e na leitura dos documentos, não em seções novas.
- **Extras só com pedido** ("O que fazemos", faixas a mais). No robô 3, só com `"extras"` no plano.
- **Logos** (convênios, parceiros, marcas atendidas) no lugar dos convênios do padrão, sempre centralizadas. Cada marca precisa de prova de que atua na cidade e logo de fonte livre. Abra o arquivo antes de usar: uma logo "GAC" do Commons era de outra empresa.
- **Primeira dobra simples e didática**: título curto + uma frase + o dado que importa (prazo, vagas) + CTA. Na hospital oftalmológico, prazo e número de vagas eram o mais importante e ganharam faixa fixa no topo.
- **Hero em duas colunas**: chamada à esquerda, mídia à direita, as duas visíveis sem rolar. No celular e tablet (≤960 px): título → texto → mídia → botões.
- **Vídeo nunca cortado**. O "palco" que abria o vídeo com recorte foi rejeitado em um site institucional.
- **Home curta** (hospital): não repete o que tem página no menu.
- **Página extensa é reprovada**. A v1 da hospital oftalmológico foi de 11.696 para 7.991 px tirando o segundo topo, o resumo em tabela e a galeria horizontal.
- **Barra fixa**: no padrão Win7, três ações (telefone verde `#0F8F42`, WhatsApp turquesa `#0B857A`, ação principal azul `#1F5FBF`); no celular, dois botões nomeados "Ligar" e "WhatsApp". O WhatsApp abre o pop-up de nome + WhatsApp.
- **Corpo clínico discreto**: lista em linhas com avatar pequeno. Nunca nome ou foto de médico real em simulação.
- **Prévia de compartilhamento** (WhatsApp/redes): logo em 1200×630. Nunca foto da RT ou de pessoa.

## Cor

- Cores e acabamento vêm da logo. Cor de fora da logo e roxo/lilás como padrão: rejeitados.
- "Dark + dourado" genérico: rejeitado (escola bilíngue; a aprovada usa turquesa, petróleo e creme reais do Instagram).
- hospital: sem tons verdes; petróleo `#0D4665`, turquesa `#55C4CC`, branco. Logo não é recolorida.
- Botões de ação no verde Win7 (`#0F8F42`, hover `#0B7A37`) quando a página segue o padrão de captação.
- No celular os tons originais da barra davam contraste 3,3:1; por isso os tons mais escuros acima.
- Temas sazonais (Outubro Rosa no laboratório) têm data para sair.

## Tipografia

- Padrão Win7: **Outfit** 400–800, fonte única. H1 "SERVIÇO EM CIDADE" com a cidade em cor de destaque.
- Autoral: fonte escolhida pela logo. Futura → Jost (chef de gastronomia). Logo fino serifado → Italiana no destaque e Cormorant nos números, porque a Italiana desenha o 1 como I (hospital oftalmológico). Hanken Grotesk leve (hospital). Montserrat 800 + Fraunces itálica em momentos emocionais (escola bilíngue). Fonte própria em cada ecossistema de marca.
- **Título gigante é reprovado**: "exagerados, sem elegância, pouco dinâmica" (hospital oftalmológico v2), "texto grande demais" (site institucional). Tipografia contida.
- Logo pequena some: o Viny achou que a página "não tinha logo". Logo com presença.

## Motion

- Aprovado: padrão Apple com GSAP + ScrollTrigger + SplitText, rolagem nativa, View Transitions entre páginas (site institucional); revelação ao rolar, contadores, linha do tempo que se preenche, parallax leve, círculos em loop contínuo (hospital oftalmológico); loop automático dos logos de convênios até 1080 px, ~24 px/s, pausa ao tocar, com cópia `aria-hidden` e `translateX(-50%)`.
- Reprovado: zoom, fontes quebrando, página longa (clínica de proctologia v1); recorte de vídeo que abre.
- "Cinematográfico" = entrada suave. "Alto padrão e elegância sempre."
- Sempre com `prefers-reduced-motion` (no loop dos convênios volta a rolagem manual).
- Glassmorphism por reflexo é sinal de IA. Exceção aceita: o Liquid Glass da Consulta Win7, feito com lente SVG.

## Copy

- Caixa de frase, sem emoji, sem travessão (vírgula, dois pontos ou "·").
- Um rótulo de CTA por intenção ("Agendar exame", "Iniciar conversa no WhatsApp").
- Sem "excelência", "inovação", "cuidado humanizado de ponta".
- Tom pelo público: elite = convite e exclusividade, nunca preço (escola bilíngue).
- Palavras vetadas por cliente ficam no ESTADO.md de cada um (hospital oftalmológico: nunca "estágio", nunca "disputada", nunca o valor da remuneração; clínica de proctologia: sem laser, sem número de parcelas; oficina de lanternagem: não citar seguradoras).
- Subtítulo visível cita os serviços anunciados, para a relevância da página de destino no Google Ads.
- Texto invisível e lista de palavras-chave escondida: recusar. É spam para o Google.
- Cronograma em "Etapa 1, 2, 3", não em meses.

## Assistente na página

- É o maior diferencial do site: painel próprio logo abaixo do banner, acima dos atalhos.
- Conversa dentro da página, como no Claude e no GPT. "Não quero janelinha, como se fosse um chatzinho."
- Antes de desenhar a interação, abrir a demo ou o HTML que o Viny indicou.

## Fotos e vídeo

- Fotos do segmento com fonte e licença (Pexels/Unsplash só como ambiência, com aviso quando combinado). Conferir o detalhe: uma foto de volante era de carro de mão inglesa.
- Foto com jaleco ou folheto de outra clínica sai ou é desfocada.
- Depoimentos em vídeo só quando o cliente enviar.
- Capa do vídeo com `?v=N` para furar o cache.

## Como ele decide

- Aprova por comparação: mande versões lado a lado (v1/v2) quando a direção for incerta.
- Manda referências de layout (site de referência A, site de referência B): seguir a referência indicada, não a dedução.
- Cobra entrega visível: uma coisa completa e testada vale mais que infraestrutura empilhada.
