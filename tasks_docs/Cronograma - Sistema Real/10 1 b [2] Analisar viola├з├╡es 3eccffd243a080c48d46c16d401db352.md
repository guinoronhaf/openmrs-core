# 10.1.b [2] Analisar violações

Blocked by: 10.1.b [1] Executar PMD (10%201%20b%20%5B1%5D%20Executar%20PMD%203eccffd243a08014ada8d2a8f11ee2d9.md), 10.1.b [1] Executar SpotBugs (10%201%20b%20%5B1%5D%20Executar%20SpotBugs%203eccffd243a080f18aaddb1c72c852d8.md)
Blocking: 10.3 Consolidar documentos (10%203%20Consolidar%20documentos%203eccffd243a0804ba1e3e510d75608dc.md)
Descrição: Catalogar 5 ou mais bad smells, com verificação visual no código.
Período: October 13, 2026 → October 24, 2026
Responsável: Guilherme, Beatriz Paiva
Revisor: Ana Lívia, FILIPE COSTA DE MORAIS
Status: Done

# 10.1.b [2] Analisar violações

Identificar 5 ou mais bad smells com SpotBugs, PMD ou outra ferramenta, e analisar a quantidade e a complexidade deles, incluindo se o problema pode ser identificado visualmente no código.

## Atividades Necessárias

- [x]  Selecionar 10 candidatos de violações de PMD e SpotBugs para filtragem final.
- [x]  **Unificar e filtrar os alertas do SpotBugs e do PMD:** Lista única, sem duplicações entre as duas ferramentas.
- [x]  **Selecionar pelo menos 5 violações mais significativas em conjunto.**
- [x]  **Documentar cada um dos 5 (pelo menos):** Para cada smell: o que é, um exemplo real (classe e arquivo), por que é um problema e qual refatoração do *Fowler* poderia resolver ele.
- [x]  **Confirmar visualmente em exemplos reais:** Abrir o código de pelo menos um caso por *smell* e verificar se é um problema real ou falso positivo. → *isso visa responder à pergunta 10.2.c do template*.
- [x]  **Dificuldades e aprendizados**

## Resultados e Artefatos

- https://docs.google.com/document/d/19wcIdi-WRPQUlPUF7CbtjKY1PzBRKxlrsHLspEBgR2Q/edit?usp=sharing

## Referências no Documento Template

- Ponto `10.2.c`
- Ponto `10.2.d`

## Dependências

- `10.1.b Rodar SpotBugs` → *dados de bad smells*
- `10.1.b Rodar PMD` → *dados de bad smells*

## Pontos de Atenção

- **Recorrente** e **Grave** são coisas diferentes. Assim, lembre de registras as colunas *frequência* e *gravidade.*
- O SpotBugs e o PMD também podem apontar o mesmo problema com nomes diferentes. Então atenção para não contar o mesmo *smell* duas vezes.