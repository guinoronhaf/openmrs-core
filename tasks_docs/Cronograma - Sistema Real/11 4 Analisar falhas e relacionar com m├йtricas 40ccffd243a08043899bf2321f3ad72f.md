# 11.4 Analisar falhas e relacionar com métricas

Blocked by: 11.2 Gerar e executar os testes (11%202%20Gerar%20e%20executar%20os%20testes%2040ccffd243a0800b9038ffaba1a525cc.md)
Blocking: 11.5 Documentar seção 11 (11%205%20Documentar%20se%C3%A7%C3%A3o%2011%2040ccffd243a0803eaa3cf541079a59e1.md)
Descrição: Descobrir se as falhas são bugs reais e se as métricas ruins da seção 10 apontavam onde os problemas estavam.
Período: November 21, 2026 → November 29, 2026
Responsável: FILIPE COSTA DE MORAIS
Revisor: Ana Lívia
Status: Assigned

# 11.4 Analisar falhas e relacionar com métricas

## Objetivo

Descobrir se as falhas são bugs reais e se as métricas ruins da seção 10 apontavam onde os problemas estavam.

## Contexto no Projeto

Esta é a tarefa que liga a seção 10 à seção 11. O roteiro pede explicitamente que as métricas e os *bad smells* coletados na análise de qualidade sejam relacionados aos resultados dos testes. Aqui é preciso separar bugs reais de testes mal gerados, que são frequentes em ferramentas automáticas, para que o documento não conte como defeito do OpenMRS algo que foi erro da ferramenta. A conclusão deste passo (houve ou não relação entre métricas e bugs) entra tanto na seção 11 quanto nas conclusões finais do projeto, e também pode ajudar o Time Evolução a justificar suas escolhas.

## Atividades

- [ ]  Para cada falha, verificar se é um bug do sistema ou um teste mal gerado.
- [ ]  Para cada bug confirmado, descrever o problema, onde ocorre e como reproduzir.
- [ ]  Comparar as classes que falharam com as de métricas extremas na seção 10 (por exemplo, `lcom`, `wmc`, `cbo`).
- [ ]  Responder: houve relação entre as métricas e os bugs? Alguma métrica que indicava problema resultou em bug?
- [ ]  Dificuldades e aprendizados

## Resultados e Artefatos

## Referências no Documento Template

- Ponto `11.1.a`
- Ponto `11.1.a.iii`

## Dependências

- Tarefa `11.2` → *lista de falhas*
- Tarefa `10.2` → *classes com métricas extremas*