# 10.1.c Executar Checkstyle

Blocked by: 0. Preparação (0%20Prepara%C3%A7%C3%A3o%203eccffd243a080aaaf60f13bf4d04cbe.md)
Blocking: 10.2 Analisar métricas (10%202%20Analisar%20m%C3%A9tricas%203eccffd243a0802dab5dfcc5e92d1cd5.md)
Descrição: Executar Checkstyle e resumir os problemas de estilo.
Período: October 5, 2026 → October 12, 2026
Responsável: FILIPE COSTA DE MORAIS
Revisor: Ana Lívia
Status: Done

# 10.1.c Executar Checkstyle

Rodar o Checkstyle para identificar problemas de estilo e disponibilizar um link público com o relatório da ferramenta.

## Atividades Necessárias

- [x]  **Documentar funcioamento e como usar o Checkstyle**.
- [x]  **Executar o Checkstyle no escopo definido na atividade 0:** Relatório completo gerado (HTML ou XML), com a versão da ferramenta e o arquivo de configuração anotados. → *Como o OpenMRS usa Maven, o caminho mais simples é o `maven-checkstyle-plugin`.*
- [x]  **Resumir os resultados:** Tabela com o total de violações por categoria e por gravidade, com as regras mais frequentes.
- [x]  **Publicar o relatório**
- [x]  **Dificuldades e aprendizados**

## Resultados e Artefatos

[https://drive.google.com/drive/folders/1f4Nk7X6Crg3-WWaalkvVcd4eNGfJViFy?usp=drive_link](https://drive.google.com/drive/folders/1f4Nk7X6Crg3-WWaalkvVcd4eNGfJViFy?usp=drive_link)

## Dependências

- `0. Preparação` → *definição de build e escopo*

## Pontos de Atenção

- O resultado depende da **configuração escolhida**. As opções mais comuns são os conjuntos prontos *Sun* e *Google*, e o Sun costuma gerar dezenas de milhares de violações num projeto grande. Registre qual foi usada e, no resumo, destaque o que realmente importa, como nomes, tamanho de métodos e documentação ausente, em vez de listar tudo.
- Verifique se o OpenMRS já traz uma configuração própria, porque aí o relatório mede o quanto o projeto segue o padrão dele mesmo.