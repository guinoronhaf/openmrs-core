# 10.1.a Coletar métricas

Blocked by: 0. Preparação (0%20Prepara%C3%A7%C3%A3o%203eccffd243a080aaaf60f13bf4d04cbe.md)
Blocking: 10.2 Analisar métricas (10%202%20Analisar%20m%C3%A9tricas%203eccffd243a0802dab5dfcc5e92d1cd5.md)
Descrição: Coletar 15 métricas com o plugin CK
Período: October 5, 2026 → October 12, 2026
Responsável: Ana Lívia
Revisor: Beatriz Paiva
Status: Done

# 10.1.a Coletar Métricas

Coletar pelo menos 15 métricas no repositório https://github.com/openmrs/openmrs-core.

## Atividades Necessárias

- [x]  **Escolher a ferramenta:** Plugin ou ferramenta (ex.: Metrics) decidido e justificado, testado antes num módulo pequeno;
- [x]  **Rodar a coleta no commit fixado:** Dados brutos exportados, com a versão da ferramenta e a configuração anotadas.
- [x]  **15 ou mais métricas**: Tabela com métricas e seus valores.
- [x]  **Registar valores extremos:** Lista das classes e métodos que mais se destacam.
- [x]  **Publicar relatório**
- [x]  **Registrar dificuldades e aprendizados**

## Resultados e Artefatos

// TO-DO

- Versão analisada: 2.7.6
- Commit fixado: `d8057a05f2796c8286bbba914350cce45793736c`
- Diretório local: `~/projeto-real/repo-openmrs`
- A ferramenta escolhida foi o CK.
- A versão declarada é `0.7.1-SNAPSHOT`.
- O commit da ferramenta foi `8a1ef916d597d33ad619d748b616bb7dbc3f0c36`.
- O teste utilizou um conjunto reduzido de arquivos Java do OpenMRS 2.7.6.
- A configuração inicial foi `false 0 false`.
- Os resultados foram exportados em CSV.
- 820 registros de classes e 9.008 registros de métodos;
- 27 métricas selecionadas, distribuídas entre classes e métodos;
- estatísticas descritivas e identificação de valores extremos;
- análise qualitativa dos métodos `validateHelper()` e `parseObs()`;
- tratamento documentado dos valores especiais do CK;
- informações da ferramenta, configuração e commit analisado.

### Dependências

- `0. Preparação`  → *definição de build e escopo*

[Link do relatório](https://docs.google.com/document/d/1PDuuKAWzMt8FbjtygJtV7SvZAb-UDsZoftYEg3A5YSY/edit?usp=sharing)