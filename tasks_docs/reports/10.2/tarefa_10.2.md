# 10.2 \- Analisar Métricas (CK)

## Guilherme Noronha

# 1\. Métricas obtidas via CK

	As métricas utilizadas neste estudo são aquelas já definidas pela ferramenta CK. O procedimento foi organizado em etapas de preparação do ambiente, definição do escopo, execução da ferramenta, processamento de arquivos CSV e identificação de valores extremos.  
	A seguir, são apresentadas algumas das métricas adotadas, acompanhadas de informações sobre seu propósito, os aspectos que mensuram e sua relação com a qualidade do projeto. Essas métricas possibilitam a identificação de pontos de melhoria, riscos e aspectos positivos, auxiliando na tomada de decisões voltadas ao aprimoramento do código.

## 1.1 Exemplos de Métricas 

	As métricas estão organizadas no seguinte formato: **Nome da Métrica (Identificador no CK): Descrição e Resultado da Métrica**.

* ***Lines of Code*** **(`loc`) \-- Class:** Mede a quantidade de linhas de código por classe. A média foi de 69,20 linhas, a mediana de 23 e o máximo de 1.305 linhas. A diferença expressiva entre a média e a mediana indica distribuição assimétrica, com algumas classes de tamanho muito maior do que outras. Nesse cenário, classes externas podem concentrar responsabilidades e dificultar a compreensão, os testes e a manutenção.  
* ***Lines of Code*** **(`loc`) \-- Method** Mede a quantidade de linhas de código por método. A média foi de 5,74 linhas, a mediana de 3 e o máximo de 221 linhas. Embora os valores centrais sejam baixos, a existência de métodos muito extensos sugere pontos que merecem inspeção, pois podem concentrar lógica complexa e dificultar a identificação de erros.  
* ***Weighted Methods per Class*** **(`wmc`)** Avalia a complexidade agregada dos métodos de uma classe. A média foi de 19,80, com mediana de 7 máximo de 373\. A assimetria existente entre os valores mediano e máximo indica que algumas classes podem concentrar quantidade elevada de complexidade, podendo exigir maior esforço de teste e manutenção.  
* ***Total Methods*** **(`totalMethodsQty`):** Contabiliza a quantidade de métodos declarados em cada classe. A média obtida foi de 10,97 métodos, a mediana de 4 e o máximo de 169\. A presença de classes com muitos métodos pode indicar concentração de funcionalidades e maior dificuldade de manutenção. Em conjunto com LOC e WMC, essa métrica auxilia na identificação de classes que merecem inspeção quanto à distribuição de responsabilidades.  
* ***Total Attributes*** **(`totalFieldsQty`):** Conta a quantidade de atributos declarados em cada classe. A média foi de 2,87 atributos, a mediana de 1 e o máximo de 203\. Embora a maioria das classes apresentem poucos atributos, valores extremos podem indicar concentração significativa de estado. Tais casos merecem inspeção contextual, especialmente quando acompanhados de muitos métodos ou baixa coesão.  
* ***Maximum Nesting Depth*** **(`maxNestedBlocksQty`):** Mede o maior nível de aninhamento das estruturas de controle em um método. Com média de 0,38, mediana e máximo de 8, os resultados sugerem que a maioria dos métodos não apresenta aninhamento significativo, mas alguns possuem estruturas profundamente aninhadas, que podem dificultar a compreensão do fluxo de execução e a elaboração de testes.  
* ***Parameters*** **(`parametersQty`):** Contabiliza a quantidade de parâmetros declarados na assinatura de cada método. A média foi de 1,05 parâmetro, a mediana de 1 e o máximo de 18\. Assinaturas com muitos parâmetros podem dificultar a compreensão e utilização dos métodos, além de sugerir oportunidades de refatoração de código.  
* ***Loops*** **(`loopsQty`):** Avalia a quantidade de estruturas de repetição em cada método. Os valores numéricos obtidos (média de 0,09 laço, máximo de 10 e mediana de 0\) apontam que a maioria dos métodos não apresenta laços, enquanto alguns concentram várias estruturas de repetição. Esses casos são passíveis de inspeção, de modo a identificar possíveis aninhamentos ou lógicas excessivamente complexas.  
* ***Comparisons*** **(`comparisonsQty`):** Conta as operações de comparação identificadas em cada método. A média foi de 0,33 comparação, a mediana de 0 e o máximo de 32\. Os valores indicam que a maioria dos métodos contém poucas comparações, mas alguns apresentam maior concentração de operações desse tipo. Esses métodos podem exigir análise adicional de suas condições e regras de decisão.  
* ***Coupling Between Objects*** **(`cbo`):** Mede o acoplamento entre uma classe e outras classes, de acordo com os relacionamentos contabilizados pela ferramenta. A média foi de 6,49, a mediana de 4 e o máximo de 62\. Valores elevados podem indicar dependências numerosas, potencialmente ampliando o impacto de alterações em outros componentes e dificultando testes isolados.  
* ***Response for a Class*** **(`rfc`):** Representa a quantidade de métodos que podem ser executados em resposta a uma solicitação direcionada a uma classe, segundo a definição do CK. A média foi de 14,97, com mediana de 4 e máximo de 309\. A diferença entre média e mediana evidencia classes com conjuntos de resposta particularmente amplos. Esses casos podem apresentar maior dificuldade para prever o comportamento e avaliar os efeitos de alterações.  
* ***Lack of Cohesion of Methods*** **(`lcom`):** Avalia a falta de coesão entre os métodos de uma classe conforme a variante LCOM implementada pelo CK. A média foi de 146,11, a mediana e 3 e o máximo de 11.476. De modo geral, a grande diferença entre média e mediana indica presença de valores extremos. Valores elevados podem indicar que os métodos compartilham poucos atributos e tratam de responsabilidades distintas.  
* ***Fan-in*** **(`fanin`):** Contabiliza dependências que chegam a uma classe, ajudando a identificar componentes dos quais muitas outras partes do sistema dependem. No relatório do CK, a média foi de 3,04, a mediana de 1 e o máximo de 85\. A diferença observada (entre média e mediana) sugere que algumas classes são utilizadas ou referenciadas por muitos outros componentes.  
* ***Depth of Inheritance Tree*** **(`dit`):** Mede a profundidade de uma classe na hierarquia de herança. A média foi de 1,73, a mediana de 1 e o máximo de 6\. Os resultados indicam que a maioria das classes possui profundidade relativamente baixa, embora existam hierarquias mais profundas. Nesse cenário, um DIT elevado pode dificultar a compreensão do comportamento herdado e a identificação da origem de funcionalidades, mas não representa necessariamente um problema de projeto.  
* ***Number of Children*** **(`noc`):** Contabiliza o número de subclasses diretas de uma classe. Em relação a essa métrica, a mediana foi de 0 e o máximo de 29\. Isso indica que muitas classes não possuem subclasses diretas, enquanto algumas ocupam posições de maior relevância nas hierarquias de herança. Um NOC elevado pode refletir uma abstração amplamente reutilizada, mas também significa que alterações na classe-pai podem afetar diversas subclasses, justificando uma análise cuidadosa.

## 1.2 Exemplos de 5 métricas com valores expressivos no *openmrs-core*

	Os 5 exemplos de métricas a seguir consideram achados que compreendem **magnitude de valores extremos**, **diferença entre os valores típicos** e **existência de exemplos concretos inspecionados no relatório**.

### *1.2.1 Lines of Code* (loc) \-- Classes e métodos

A métrica apresentou média de 69,20 linhas e mediana de 23 no nível de classe, com máximo de 1.305 linhas em `org.openmrs.api.db.hibernate.HibernateConceptDAO`. No nível de método, a média foi de 5,74 linhas e mediana de 3, mas `ORUR01Handler.parseObs()` atingiu 221 linhas.

A diferença entre as medianas e os máximos evidencia que alguns componentes são consideravelmente maiores que os valores típicos do escopo analisado. Classes ou métodos extensos podem concentrar responsabilidades e dificultar a compreensão, a localização de defeitos e a realização de alterações. O relatório inspecionou `parseObs()` e identificou numerosas condicionais, tratamentos de exceções e operações de conversão de dados HL7, reforçando a relevância de investigar sua estrutura.

### *1.2.2 Weighted Methods per Class* (wmc) \-- Classe

A métrica apresentou média de 19,80, mediana de 7 e máximo de 373, registrado em `org.openmrs.util.OpenmrsUtil`. No nível de método, o relatório também identificou valores expressivos. `ObsValidator.validateHelper()` apresentou WMC igual a 60, enquanto `ORUR01Handler.parseObs()` apresentou 56\.

A distância entre a mediana e o máximo indica que a complexidade não está distribuída uniformemente entre as classes. Os métodos inspecionados concentram condicionais, verificações e caminhos de execução, características que podem aumentar o esforço necessário para compreender e testar o código. Esses resultados tornam a complexidade uma dimensão importante para a análise de manutenibilidade.

### *1.2.3 Coupling Between Objects* (cbo)

O CBO apresentou média de 6,49, mediana de 4 e máximo de 62, registrado em `org.openmrs.api.context.Context`. Essa mesma classe também apresentou os maiores valores de *CBO Modified* (136) e *Fan-out* (62).

O resultado destaca `Context` como um componente com numerosos relacionamentos identificados pela ferramenta. Um acoplamento elevado pode ampliar o impacto de alterações e tornar necessário verificar mais componentes durante a manutenção. Entretanto, o relatório também observa que a classe exerce uma função central na aplicação. Dessa forma, parte das dependências pode decorrer de seu papel arquitetural, e não necessariamente de um defeito de projeto.

### *1.2.4 Fan-in* (fanin)

A métrica apresentou média de 3,04, mediana de 1 e máximo de 85, registrado em `org.openmrs.User`. A diferença entre a mediana e o máximo sugere que determinadas classes concentram muito mais dependências de entrada que a maioria. Isso merece atenção porque alterações em componentes amplamente utilizados podem afetar diversas partes do sistema. No caso de `User`, o relatório considera plausível que seu papel na representação dos usuários explique parte desse resultado.

### *1.2.5 Lack of Cohesion of Methods* (lcom)

A métrica apresentou média de 146,11, mediana de 3 e máximo de 11.476. A discrepância muito expressiva entre a média e a mediana indica a influência de valores extremos na distribuição. Isso torna inadequado interpretar a média isoladamente como representativa das classes analisadas. O valor máximo justifica investigar a classe correspondente e verificar se seus métodos estão relacionados a responsabilidades distintas. Contudo, como a escala e o comportamento de LCOM dependem de sua formulação, o valor extremo não comprova, por si só, falta de coesão efetiva.

# 2\. Análise/Síntese Crítica

A análise das 15 métricas coletadas indica que, embora o módulo api do *OpenMRS* apresente uma estrutura funcional consolidada, existem indícios relevantes de fragilidades em sua qualidade estrutural, especialmente quanto à complexidade e ao acoplamento de determinados componentes. A presença de classes extensas, como HibernateConceptDAO, com 1.305 linhas, e métodos complexos, como ORUR01Handler.parseObs(), com 221 linhas e *Weighted Methods per Class* igual a 56, evidencia pontos potencialmente difíceis de compreender, testar e manter. 

Além disso, os valores de acoplamento observados em Context (cbo \= 62\) e de Fan-in em User (85) demonstram que determinadas classes concentram numerosas relações de dependência, o que pode aumentar o impacto de alterações nesses componentes. A expressiva diferença entre a mediana e o valor máximo de lcom também sinaliza a necessidade de investigar possíveis problemas de coesão em classes específicas. Portanto, os resultados não sustentam uma avaliação inteiramente favorável da qualidade estrutural do módulo, pois revelam componentes que merecem atenção prioritária.

A inspeção do código reforça essa avaliação. `ORUR01Handler.parseObs()` concentra condicionais, tratamento de exceções e operações de conversão de dados HL7, enquanto `ObsValidator.validateHelper()` apresenta complexidade elevada, com diversas verificações e caminhos de execução. Essas características podem dificultar a manutenção e ampliar o esforço necessário para validar alterações. 

Em suma, pode-se concluir que o módulo apresenta pontos de fragilidade estrutural que justificam ações direcionadas de refatoração, sobretudo nos componentes com valores extremos de complexidade e acoplamento. Entretanto, essa conclusão não implica que todo o módulo possua baixa qualidade. As métricas identificam áreas de risco, mas devem ser interpretadas em conjunto com a inspeção do código e os resultados da análise de *bad smells*. A priorização dessas áreas permitirá direcionar melhorias para a legibilidade, a manutenibilidade e a redução da complexidade, utilizando a reaplicação das métricas para verificar se as intervenções produziram resultados positivos.

