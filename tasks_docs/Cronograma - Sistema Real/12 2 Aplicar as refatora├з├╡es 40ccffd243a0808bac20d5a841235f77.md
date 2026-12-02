# 12.2 Aplicar as refatorações

Blocked by: 12.1 Planejar as refatorações (12%201%20Planejar%20as%20refatora%C3%A7%C3%B5es%2040ccffd243a0806ebc13f8ac3f4712cd.md)
Blocking: 12.3 Comprar métricas antes e depois (12%203%20Comprar%20m%C3%A9tricas%20antes%20e%20depois%2040ccffd243a080968753c3e8db0dfa7d.md)
Descrição: Executar as mudanças sem alterar o comportamento do sistema.
Período: November 15, 2026 → November 24, 2026
Responsável: Guilherme, Ana Lívia
Revisor: Beatriz Paiva, FILIPE COSTA DE MORAIS
Status: Assigned

# 12.2 Aplicar as refatorações

## Objetivos

Executar as mudanças sem alterar o comportamento do sistema.

## Contexto no Projeto

Esta é a tarefa de maior esforço da Evolução e a que mais usa o resultado da Preparação. Como refatorar significa mudar a estrutura sem mudar o comportamento, cada mudança só vale se os testes continuarem passando, e a linha de base da tarefa 11.0 é a referência para isso. Fazer um *commit* por refatoração é o que permite gerar, na tarefa 12.4, o *diff* de cada mudança, que o roteiro exige.

## Atividades

- [ ]  Aplicar um refactoring por vez, com um commit separado e mensagem clara.
- [ ]  Rodar os testes depois de cada commit e corrigir se algum quebrar.
- [ ]  Se possível, usar os refactorings automáticos da IDE.
- [ ]  Salvar o diff de cada mudança.
- [ ]  Dificuldades e aprendizados

## Resultados e Artefatos

## Referências no Documento Template

- Ponto `12.1.f`
- Ponto `12.2.a`
- Ponto `12.3.a`

## Dependências

- Tarefa `12. 1` → *lista de refatorações*
- Tarefa `11.0` → *testes existentes, utilizados para verificar o comportamento*