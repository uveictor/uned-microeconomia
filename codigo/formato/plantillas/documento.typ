// Nombres que usa Pandoc 3.1 y que Typst ha cambiado
#let diff = sym.partial
#set document(title: "$titulo$")
#set page(paper: "a4", margin: 2.5cm, flipped: $apaisado$, numbering: "1", number-align: right + top)
#set text(font: "Libertinus Serif", size: 11.5pt, lang: "es")
#set par(justify: false, leading: 0.8em, spacing: 1.35em)
#show heading: set block(sticky: true)
#show heading.where(level: 1): it => { set text(size: 15pt); block(above: 1.8em, below: 0.9em, it) }
#show heading.where(level: 2): it => { set text(size: 12.5pt); block(above: 1.5em, below: 0.8em, it) }
#show math.equation: set text(size: 11.5pt)
#show raw: set text(size: 9.5pt)
#show link: set text(fill: rgb("#1f4e8c"))
#set table(inset: (x: 3.5pt, y: 3.2pt), stroke: (x, y) => if y == 0 { (bottom: 0.5pt) })
#show table: it => {
  set text(size: $letra_tabla$)
  set par(leading: 0.5em, justify: false)
  block(stroke: (top: 1pt, bottom: 1pt), breakable: $apaisado$, sticky: true, it)
}
#show table.cell.where(y: 0): strong
#let rotulo(c) = block(above: 1.6em, below: 0.5em, sticky: true, text(size: 10.5pt, strong(c)))
#let titulo_tabla(c) = block(below: 0.7em, sticky: true, text(size: 10.5pt, emph(c)))
#let nota(c) = block(above: 0.7em, below: 1.6em, { set par(leading: 0.55em); text(size: 9pt, c) })
#let blockquote(c) = block(inset: (left: 0.8cm, right: 0.4cm), stroke: (left: 1.5pt + rgb("#9aa5b1")), above: 1.4em, below: 1.4em, c)
#let portada(c) = { set align(center); c }
#let referencias(c) = { set par(hanging-indent: 1.27cm, spacing: 0.95em); c }

#v(5.5cm)
#align(center, text(size: 21pt, strong[$titulo$]))
#align(center, text(size: 14pt)[$subtitulo$])
#v(1.5cm)

$body$
