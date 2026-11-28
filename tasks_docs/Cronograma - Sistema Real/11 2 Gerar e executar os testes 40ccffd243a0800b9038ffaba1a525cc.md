# 11.2 Gerar e executar os testes

Blocked by: 11.1 Escolher ferramenta e escopo de testes (11%201%20Escolher%20ferramenta%20e%20escopo%20de%20testes%2040ccffd243a080ecb3b4e1a15b0a70af.md)
Blocking: 11.4 Analisar falhas e relacionar com métricas (11%204%20Analisar%20falhas%20e%20relacionar%20com%20m%C3%A9tricas%2040ccffd243a08043899bf2321f3ad72f.md), 11.3 Medir cobertura e mutação (11%203%20Medir%20cobertura%20e%20muta%C3%A7%C3%A3o%2040ccffd243a080e192bdc2f3ca67ef40.md)
Descrição: Gerar os testes automaticamente e executá-los, para saber quantos existem e quantos falham.
Período: November 15, 2026 → November 20, 2026
Responsável: Beatriz Paiva
Revisor: Ana Lívia
Status: Assigned

# 11.2 Gerar e executar os testes

## Objetivo

Gerar os testes automaticamente e executá-los, para saber quantos existem e quantos falham.

## Contexto no Projeto

Esta tarefa produz o material bruto de toda a seção 11. A cobertura e a mutação (11.3) são medidas sobre os testes gerados aqui, e as falhas encontradas são o ponto de partida da análise de bugs (11.4). Também há uma ligação com a Evolução, já que os testes de regressão gerados podem servir como rede de segurança extra para o Time Evolução na tarefa 12.2, caso passem de forma estável. Por isso é importante guardar os logs e os números com cuidado. A seção 11 do documento vai precisar da contagem de testes gerados, aprovados e com falha, e do processo seguido.

## Atividades

- [ ]  Rodar a ferramenta pelo terminal nos pacotes definidos.
- [ ]  Executar os testes gerados com JUnit.
- [ ]  Anotar o total de testes gerados, aprovados e com falha.
- [ ]  Guardar os *logs* e *prints* da tela em cada etapa.
- [ ]  Dificuldades e aprendizados.

## Resultados e Artefatos

## Referências no Documento Template

- Ponto `11.1.a`
- Ponto `11.a.1.iv`
- Ponto `11.a.1.v`
- Ponto `11.2.1`
- Ponto `11.2.2`

## Dependências

- Tarefa `11.1` → *ferramenta e pacotes definidos*