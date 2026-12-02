# 12.1 Planejar as refatorações

Blocked by: 11.0 Preparação (11%200%20Prepara%C3%A7%C3%A3o%2040ccffd243a0803b859bd6e473601066.md)
Blocking: 12.2 Aplicar as refatorações (12%202%20Aplicar%20as%20refatora%C3%A7%C3%B5es%2040ccffd243a0808bac20d5a841235f77.md)
Descrição: Escolher o que será refatorado e por quê, antes de mexer no código.
Período: November 9, 2026 → November 14, 2026
Responsável: Guilherme
Revisor: FILIPE COSTA DE MORAIS
Status: Assigned

# 12.1 Planejar as refatorações

## Objetivo

Escolher o que será refatorado e por quê, antes de mexer no código.

## Contexto no Projeto

A seção 10 terminou com a recomendação de refatorar pontualmente os componentes de maior risco, em vez de corrigir violações de formatação em massa. O roteiro exige pelo menos 5 *refatorings* diferentes, cerca de 100 linhas de diferença e uma motivação baseada em sintomas das ferramentas, então a escolha precisa ser feita com critério e registrada. Também é aqui que se guardam as métricas iniciais (rodando o CK antes de qualquer mudança), porque sem elas a comparação da tarefa 12.3 não teria valor. O plano orienta todas as tarefas de Evolução seguintes.

## Atividades

- [ ]  Listar os problemas da seção 10 que podem ser corrigidos com refatoração (métodos longos, muitos parâmetros, aninhamento profundo, código morto, classes grandes).
- [ ]  Escolher 5 problemas que usem refatorações diferentes de Fowler.
- [ ]  Para cada um, indicar o arquivo, o trecho, a métrica ou o alerta que o motiva e o refactoring que será aplicado.
- [ ]  Estimar as linhas de diferença, com meta total de cerca de 100.
- [ ]  Rodar o CK antes de qualquer mudança para guardar as métricas iniciais.
- [ ]  Dificuldades e aprendizados

## Resultados e Artefatos

## Referências no Documento Template

- Ponto `12.1.a`
- Ponto `12.1.b`
- Ponto `12.1.b.i`
- Ponto `12.1.c`

## Dependências

- Tarefa `11.0` → *testes rodando*
- Tarefa `10.1.b [2]` → *problemas candidatos*
- Tarefa `10.2` → *métricas que motivam as mudanças*