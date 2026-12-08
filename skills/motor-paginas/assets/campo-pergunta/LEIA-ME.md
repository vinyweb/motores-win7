# Campo de pergunta (texto + microfone)

Componente pronto para copiar em qualquer landing page. Não precisa de servidor nem de script de fora.

`exemplo.html` abre sozinho no navegador e mostra o campo funcionando. Para usar numa página:

1. Copie o bloco entre os comentários `CAMPO DE PERGUNTA` e `FIM DO CAMPO DE PERGUNTA` para dentro do banner, abaixo da chamada.
2. Copie os estilos que começam em `/* campo de pergunta` e o último `<script>` do arquivo (o que começa com `/* Campo de pergunta`).
3. Aponte as variáveis `--marca`, `--verde`, `--h-texto`, `--h-linha` e `--h-cidade` para as cores da página.
4. Troque o catálogo (`<script type="application/json" id="w7-perguntas">`): cada item tem `id`, `palavras` (sem acento, minúsculas), `resposta` e `botao`. Só entra dado confirmado. Tudo que estiver marcado `TROCAR` precisa ser substituído antes de a página sair.
5. O botão da resposta abre o elemento com `id="agendar"` (o pop-up do formulário de WhatsApp da Win7) e passa a dúvida em `data-texto-wa`. O pop-up do exemplo é só um substituto.

Regras:
- O campo não é um `<form>`: formulário na página só o da Win7.
- Toda resposta leva ao WhatsApp. Só o item com `"urgencia": true` não leva: mostra o 192.
- Preço, horário de atendimento, preparo e cobertura de plano nunca em número: a equipe confirma pelo WhatsApp.
- Sem reconhecimento de voz no navegador, o botão do microfone some e o texto continua funcionando.
- O evento `pergunta_ia` leva só o tema (`id` do item), nunca o texto digitado.
- Conferir em 375 px: campo e microfone cabem, uma pergunta responde na página, o botão abre o formulário.
