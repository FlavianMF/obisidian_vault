---
title: "python-pptx: substituir texto que cruza runs apaga a formatação"
type: trap
created: 2026-11-21
moc: "Design de Interface com Agente"
tags: [trap, traycer-residencia-cariri-projects-fierce-platypus-4b4176ff7fd5]
candidate_id: "2fcd21fd"
tier: "L2"
score: 0.85
provenance: sb-nightly-triage
confidence: low
---

# python-pptx: substituir texto que cruza runs apaga a formatação

## Contexto
Ao trabalhar com o módulo `python-pptx` para manipular apresentações PowerPoint, é comum precisar substituir texto em parágrafos. No entanto, quando o texto atravessa dois runs (por exemplo, um run em negrito seguido por outro em formato normal), a simples substituição de texto pode resultar na perda da formatação.

## Detalhes
Ao tentar substituir texto que cruza runs, o módulo `python-pptx` pode juntar tudo no primeiro run, resultando em um parágrafo inteiro em negrito. Para evitar isso, é necessário substituir cada run individualmente ou reaplicar a formatação (negrito, cor, tamanho) após a substituição.

### Exemplo de código
```python
from pptx import Presentation

prs = Presentation('example.pptx')
slide = prs.slides[0]
paragraph = slide.shapes[0].text_frame.paragraphs[0]

for run in paragraph.runs:
    if 'texto a substituir' in run.text:
        run.text = run.text.replace('texto a substituir', 'novo texto')

# Reaplicar formatação
for run in paragraph.runs:
    if 'novo texto' in run.text:
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 255)
        run.font.size = Pt(12)

prs.save('modified_example.pptx')
```

## Próximos passos
- Testar o código em diferentes cenários.
- Verificar se a formatação é mantida corretamente após a substituição.
- Considerar a renderização da apresentação usando `soffice` e `pdftoppm` para visualizar os resultados.

## Conexões
- [[Design de Interface com Agente]]
