# 11.1 Escolher ferramenta e escopo de testes

Blocked by: 11.0 Preparação (11%200%20Prepara%C3%A7%C3%A3o%2040ccffd243a0803b859bd6e473601066.md)
Blocking: 11.2 Gerar e executar os testes (11%202%20Gerar%20e%20executar%20os%20testes%2040ccffd243a0800b9038ffaba1a525cc.md)
Descrição: Determinar qual ferramenta de geração de testes funciona no OpenMRS e em quais pacotes, para não perder tempo com uma que não roda.
Período: November 9, 2026 → November 14, 2026
Responsável: FILIPE COSTA DE MORAIS
Revisor: Guilherme
Status: Assigned

# 11.1 Escolher ferramenta e escopo de testes

## Objetivo

Descobrir cedo qual ferramenta de geração de testes funciona no OpenMRS e em quais pacotes.

## Contexto no Projeto

Esta é a tarefa que mais pode atrasar a seção 11, porque ferramentas como EvoSuite e Randoop costumam falhar por incompatibilidade de versão do Java ou de plugin Maven. Todas as tarefas seguintes de testes (11.2 a 11.5) dependem do que for decidido aqui, então erros descobertos tarde custam muito. O escopo também precisa ser escolhido com critério, pois usar as métricas ruins da seção 10 (classes com `lcom`, `wmc` ou `cbo` altos) faz com que a análise de 11.4 tenha mais chance de encontrar relação entre métricas e bugs. O roteiro permite testar só uma parte do sistema se a ferramenta não rodar no todo, e esta tarefa é onde essa decisão é tomada e justificada.

## Atividades

- [ ]  Testar pelo menos duas ferramentas (por exemplo, Randoop e EvoSuite) em 1 ou 2 classes pequenas.
- [ ]  Registrar os erros de cada tentativa (ex.: versão de Java, plugin Maven, ou erro de dependências).
- [ ]  Escolher a ferramenta que melhor funcionar.
- [ ]  Definir os pacotes do `api/` que serão testados, se a ferramenta não rodar no módulo inteiro.
- [ ]  Dificuldades e Aprendizados.

## Resultados e Artefatos

## Referências no Documento Template

- Ponto `11.1.a.i`
- Ponto `11.2.1`

## Dependências

- Tarefa `11.0`  → *ambiente compilando*
- Tarefa `10.2`  → *classes com métricas ruins, para escolher o escopo*