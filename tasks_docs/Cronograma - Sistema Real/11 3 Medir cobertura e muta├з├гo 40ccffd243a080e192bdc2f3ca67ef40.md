# 11.3 Medir cobertura e mutação

Blocked by: 11.2 Gerar e executar os testes (11%202%20Gerar%20e%20executar%20os%20testes%2040ccffd243a0800b9038ffaba1a525cc.md)
Blocking: 11.5 Documentar seção 11 (11%205%20Documentar%20se%C3%A7%C3%A3o%2011%2040ccffd243a0803eaa3cf541079a59e1.md)
Descrição: Avaliar quanto do código os testes cobrem e se eles realmente detectam defeitos.
Período: November 21, 2026 → November 27, 2026
Responsável: Beatriz Paiva
Revisor: Guilherme
Status: Assigned

# 11.3 Medir cobertura e mutação

## Objetivo

Avaliar quanto do código os testes cobrem e se eles realmente detectam defeitos.

## Contexto no Projeto

Testes gerados automaticamente podem executar muito código e ainda assim verificar pouco. A cobertura mostra quanto do código foi executado, e a mutação mostra se os testes percebem quando o código muda. As duas medidas juntas dão a medida real de qualidade dos testes da tarefa 11.2, e é com elas que a seção 11 vai discutir os limites da geração automática. Esta tarefa roda em paralelo com a 11.4, já que as duas dependem apenas da execução dos testes. O Pitest costuma ser lento em projetos grandes, então o escopo pode precisar ser reduzido, e essa decisão deve ser justificada no texto.

## Atividades

- [ ]  Rodar uma ferramenta de cobertura (por exemplo, JaCoCo) nos pacotes testados e anotar linhas e ramos cobertos.
- [ ]  Rodar o Pitest nos mesmos pacotes e anotar o percentual de mutantes mortos.
- [ ]  Se o Pitest for lento, reduzir o escopo e justificar.
- [ ]  Publicar relatórios com link público.
- [ ]  Dificuldades e Aprendizados.

## Resultados e Artefatos

## Referências no Documento Template

- Ponto `11.1.a.ii`
- Ponto `11.1.b`
- Ponto `11.2.3`
- Ponto `11.2.4`

## Dependências

- Tarefa `11.2` → *testes executando*