# 10.1.b [1] Executar PMD

Blocked by: 0. Preparação (0%20Prepara%C3%A7%C3%A3o%203eccffd243a080aaaf60f13bf4d04cbe.md)
Blocking: 10.1.b [2] Analisar violações (10%201%20b%20%5B2%5D%20Analisar%20viola%C3%A7%C3%B5es%203eccffd243a080c48d46c16d401db352.md)
Descrição: Executar PMD e levantar resultados
Período: October 5, 2026 → October 12, 2026
Responsável: Guilherme
Revisor: FILIPE COSTA DE MORAIS
Status: Done

# 10.1.b [1] Executar PMD

Rodar ferramentas de análise estática (PMD), identificar **5 ou mais bad smells** e disponibilizar um link público com o relatório.

A ideia aqui é apenas fazer a execução e o registro. A definição dos *bad smells* será feita na seção 10.5.

## Atividades Necessárias

- [x]  **Documentar funcionamento e como usar o PMD.**
- [x]  **Executar o PMD no escopo definido na atividade 0:** Relatório completo gerado (HTML ou XML), com a versão da ferramenta e o conjunto de regras (*ruleset*) anotados. → *Como o OpenMRS usa Maven, o caminho mais simples é o `maven-pmd-plugin`.*
- [x]  **Resumir resultados:** Tabela com o total de alertas por categoria e por gravidade, além de lista dos alertas mais relevantes para a tarefa 10.5 → *indicar classe e arquivo.*
- [x]  **Publicar relatório**
- [x]  **Dificuldades e aprendizados**

## Resultados e Artefatos

- https://docs.google.com/spreadsheets/d/12V_b6dIvE7EhZzfmC0uRNdcbzSPh-E7i1N3muPrUnes/edit?usp=sharing → *Planilha com dados do PMD*

[https://docs.google.com/document/d/1kb2ZhaZyKoGGOlyTcdjJNm8TKBxmvNmgLudKyEuRndY/edit?usp=drive_link](https://docs.google.com/document/d/1kb2ZhaZyKoGGOlyTcdjJNm8TKBxmvNmgLudKyEuRndY/edit?usp=drive_link)

### Dependências

- `0. Preparação`  → *definição de build e escopo*