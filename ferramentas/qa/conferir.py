"""Conferência de página para o motor-paginas.

Uso:
    python -I conferir.py <url> [pasta_de_saida]

Faz, sem alterar nada no site:
  1. captura a página em 375, 768 e 1440 px (primeira dobra + rolagem por seções)
  2. mede rolagem horizontal, erros de console e imagens quebradas ou sem alt
  3. roda o axe-core (acessibilidade) em 375 e 1440

Saída: capturas PNG e relatorio.json na pasta de saída; resumo no terminal.
Usa o Edge instalado (channel msedge), que toca H.264.
"""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
AXE = AQUI / "node_modules" / "axe-core" / "axe.min.js"
LARGURAS = [(375, 812), (768, 1024), (1440, 900)]

MEDIR = """() => {
  const d = document.documentElement;
  const imgs = [...document.images];
  return {
    larguraJanela: innerWidth,
    larguraConteudo: d.scrollWidth,
    alturaPagina: d.scrollHeight,
    imagensQuebradas: imgs.filter(i => i.complete && i.naturalWidth === 0 && i.loading !== 'lazy').map(i => i.currentSrc || i.src),
    imagensSemAlt: imgs.filter(i => !i.hasAttribute('alt')).map(i => i.currentSrc || i.src),
    titulo: document.title,
    h1: [...document.querySelectorAll('h1')].map(h => h.innerText.trim()),
  };
}"""


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    url = sys.argv[1]
    saida = Path(sys.argv[2] if len(sys.argv) > 2 else "conferencia").resolve()
    saida.mkdir(parents=True, exist_ok=True)
    relatorio = {"url": url, "larguras": {}}
    falhas = 0

    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="msedge", headless=True)
        for largura, altura in LARGURAS:
            contexto = navegador.new_context(viewport={"width": largura, "height": altura}, bypass_csp=True)
            pagina = contexto.new_page()
            erros = []
            pagina.on("console", lambda m, e=erros: e.append(m.text) if m.type == "error" else None)
            pagina.on("pageerror", lambda ex, e=erros: e.append(str(ex)))
            pagina.goto(url, wait_until="load", timeout=60000)
            pagina.wait_for_timeout(1500)

            medida = pagina.evaluate(MEDIR)
            # capturas por seção: página inteira deixa imagem lazy em branco
            passo = altura
            total = min(medida["alturaPagina"], passo * 12)
            y, n = 0, 0
            while y < total:
                pagina.evaluate("y => window.scrollTo(0, y)", y)
                pagina.wait_for_timeout(450)
                pagina.screenshot(path=str(saida / f"{largura}-{n:02d}.png"))
                y += passo
                n += 1
            medida = pagina.evaluate(MEDIR)

            item = {
                "rolagemHorizontal": medida["larguraConteudo"] > medida["larguraJanela"],
                "sobraPx": medida["larguraConteudo"] - medida["larguraJanela"],
                "errosConsole": erros,
                "imagensQuebradas": medida["imagensQuebradas"],
                "imagensSemAlt": medida["imagensSemAlt"],
                "capturas": n,
                "titulo": medida["titulo"],
                "h1": medida["h1"],
            }

            if largura in (375, 1440):
                pagina.evaluate("() => window.scrollTo(0, 0)")
                pagina.add_script_tag(path=str(AXE))
                axe = pagina.evaluate("async () => await axe.run(document, {resultTypes: ['violations']})")
                item["axe"] = [
                    {
                        "regra": v["id"],
                        "impacto": v.get("impact"),
                        "ajuda": v["help"],
                        "ocorrencias": len(v["nodes"]),
                        "exemplo": v["nodes"][0]["target"] if v["nodes"] else None,
                    }
                    for v in axe["violations"]
                ]

            relatorio["larguras"][str(largura)] = item
            contexto.close()

            graves = [a for a in item.get("axe", []) if a["impacto"] in ("serious", "critical")]
            problema = item["rolagemHorizontal"] or item["errosConsole"] or item["imagensQuebradas"] or graves
            falhas += 1 if problema else 0
            print(f"[{largura}px] rolagem horizontal: {'SIM (+%dpx)' % item['sobraPx'] if item['rolagemHorizontal'] else 'não'}"
                  f" | erros de console: {len(item['errosConsole'])}"
                  f" | imagens quebradas: {len(item['imagensQuebradas'])}"
                  f" | sem alt: {len(item['imagensSemAlt'])}"
                  + (f" | axe: {len(item['axe'])} regras ({len(graves)} graves)" if "axe" in item else ""))
        navegador.close()

    (saida / "relatorio.json").write_text(json.dumps(relatorio, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Relatório e capturas em: {saida}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
