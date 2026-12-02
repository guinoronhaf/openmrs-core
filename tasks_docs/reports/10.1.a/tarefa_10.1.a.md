# 10.1.a  \- Coletar Métricas

## Ana Lívia Celestino

A coleta de métricas foi conduzida por meio de análise estática do código-fonte Java do OpenMRS Core, utilizando a ferramenta CK. O procedimento foi organizado em etapas de preparação do ambiente, definição do escopo, execução da ferramenta, processamento dos arquivos CSV e identificação de valores extremos.

# 1\. Objetivos:

* Selecionar e justificar uma ferramenta adequada à coleta de métricas de software em projetos Java;  
* Validar o funcionamento da ferramenta em uma amostra reduzida do código-fonte;  
* Executar a coleta de métricas em um escopo definido do OpenMRS Core;  
* Organizar os resultados e calcular estatísticas descritivas das métricas selecionadas;  
* Identificar classes e métodos com valores extremos;  
* Examinar qualitativamente componentes destacados pelos resultados.  
* Documentar as configurações, limitações e dificuldades encontradas durante o processo.

# 2\. Escolha da Ferramenta: **CK**

A análise de métricas foi realizada com a ferramenta **CK**, desenvolvida por Mauricio Aniche e que permite extrair métricas de software a partir do código-fonte Java, por isso não se exige a execução das funcionalidades do sistema analisada; a ferramenta está disponibilizada como projeto de código aberto no GitHub.   
A seleção da CK foi motivada principalmente por sua compatibilidade com a linguagem Java, pela variedade de métricas disponibilizadas e pela possibilidade de executar a análise por meio da linha de comando. A ferramenta também permite exportar os resultados em arquivos CSV, facilitando a organização dos dados e seu processamento posterior por scripts.  
Os dados coletados foram posteriormente processados por um script desenvolvido em Python, no qual nos foi permitido a obtenção de estatísticas descritivas e a identificação de classes e métodos com valores extremos. 

## 2.1 Identificação da ferramenta: 

A ferramenta utilizada apresenta as seguintes informações:

* **Nome:** CK (Java Code Metrics).  
* **Repositório:** [https\://github.com/mauricioaniche/ck](https://github.com/mauricioaniche/ck)  
* **Versão declarada no projeto:** 0.7.1-SNAPSHOT.  
* **Commit utilizado:** 8a1ef916d597d33ad619d748b616bb7dbc3f0c36.  
* **Forma de execução:** aplicação Java pela linha de comando.  
* **Formato dos resultados:** arquivos CSV.  
* 

## 2.2 Instalação e Preparação: 

Inicialmente, o repositório da CK foi obtido e preparado no ambiente local. Como a ferramenta é desenvolvida em Java e utiliza o Apache Maven, sua construção foi realizada com o comando:

mvn clean compile package

Após a construção, foi gerado o arquivo executável:

ck-0.7.1-SNAPSHOT-jar-with-dependencies.jar

Esse arquivo reúne os componentes necessários para executar a ferramenta por meio do Java.

O ambiente utilizado na atividade contou com Java 21 e Apache Maven 3.8.7.

## 2.3 Validação prévia:

Antes da execução da coleta completa, foi realizado um teste com uma amostra reduzida do código-fonte do OpenMRS Core.

Foram selecionados três arquivos Java:

* DoubleRange.java  
* NaturalStrings.java  
* DateUtil.java

A execução da CK sobre essa amostra gerou os arquivos class.csv e method.csv, confirmando que a ferramenta conseguia processar os arquivos selecionados e produzir resultados estruturados.

## 2.4 Vantagens e Limitações identificadas:

Entre as principais vantagens observadas estão a execução automatizada, a variedade de métricas disponíveis, a exportação em formato CSV e a possibilidade de analisar o código-fonte sem executar o sistema.

Entretanto, a utilização da CK também exige cuidados na interpretação dos resultados. A ferramenta produz medidas quantitativas que, isoladamente, não determinam a qualidade de uma classe ou método. Valores elevados de complexidade ou acoplamento, por exemplo, podem indicar componentes que merecem investigação, mas não comprovam necessariamente a existência de defeitos. 

# 3\. Delimitação do Escopo

Considerando a estrutura modular do projeto, a coleta de métricas foi delimitada ao código-fonte Java do módulo api, localizado no diretório: api/src/main/java  
A coleta produziu **820 registros de classes e 9.008 registros de métodos,** 	que constituem a base dos resultados quantitativos apresentados neste documento.   
É importante ressaltar que esses números correspondem ao escopo analisado, não devendo ser interpretados como a quantidade total de classes e métodos de todo o repositório OpenMRS Core. 

# 4\. Processamento dos dados

## 4.1 Ambiente de execução:

As atividades foram realizadas em ambiente Linux, utilizando as seguintes ferramentas:

| COMPONENTE | VERSÃO/IDENTIFICAÇÃO |
| ----- | ----- |
| Linguagem do projeto | Java |
| Java instalado  | OpenJDK 21.0.12 |
| Apache Maven  | 3.8.7 |
| Git | 2.43.0 |
| Python | 3.12.3 |
| Ferramenta de métricas | CK 0.71-SNAPSHOT |

## 4.1 Definição do Escopo e controle de versão:

O projeto analisado foi o OpenMRS Core, disponível em:

[https\://github.com/openmrs/openmrs-core](https://github.com/openmrs/openmrs-core)

Para garantir a reprodutibilidade da coleta, foi utilizada a revisão identificada pelo commit:

d8057a05f2796c8286bbba914350cce45793736c

A análise foi delimitada ao diretório: api/src/main/java

Esse diretório contém o código-fonte Java principal do módulo api. A delimitação excluiu os demais módulos do repositório e os arquivos de teste localizados fora desse caminho.

## 4.3 Configuração e execução da ferramenta CK:

Após a compilação da ferramenta, a coleta foi executada com o seguinte comando:

java \-Xmx4g \-jar target/ck-0.7.1-SNAPSHOT-jar-with-dependencies.jar \\  
  \~/projeto-real/repo-openmrs/api/src/main/java \\  
  false 0 false \\  
  \~/projeto-real/resultados-metricas/coleta-api

Os argumentos utilizados foram:

| Argumento | Finalidade |
| :---: | :---: |
| \-Xmx4g | Define um limite máximo de 4 GB para a memória heap da JVM |
| Caminho do módulo api | Indica o diretório de código-fonte a ser analisado |
| Primeiro false | Não habilita a utilização de JARs externos adicionais |
| 0 | Utiliza a configuração automática de particionamento |
| Segundo false | Desabilita a coleta adicional de métricas de variáveis e campos |
| Diretório coleta-api | Define o local de gravação dos resultados |

Após a compilação da ferramenta, a coleta foi executada com o seguinte comando:

java \-Xmx4g \-jar target/ck-0.7.1-SNAPSHOT-jar-with-dependencies.jar \\  
  \~/projeto-real/repo-openmrs/api/src/main/java \\  
  false 0 false \\  
  \~/projeto-real/resultados-metricas/coleta-api

Os argumentos utilizados foram:

| Argumento | Finalidade |
| :---: | :---: |
| \-Xmx4g | Define um limite máximo de 4 GB para a memória heap da JVM |
| Caminho do módulo api | Indica o diretório de código-fonte a ser analisado |
| Primeiro false | Não habilita a utilização de JARs externos adicionais |
| 0 | Utiliza a configuração automática de particionamento |
| Segundo false | Desabilita a coleta adicional de métricas de variáveis e campos |
| Diretório coleta-api | Define o local de gravação dos resultados |

A execução produziu arquivos CSV contendo os valores das métricas identificadas pela CK.

Os dois arquivos utilizados nesta análise foram:

* class.csv: contém os registros de métricas referentes às classes.  
* method.csv: contém os registros de métricas referentes aos métodos.

Foram obtidos 820 registros no nível de classe e 9.008 registros no nível de método, desconsiderando as linhas de cabeçalho.

## 4.4 Seleção das Métricas

Foi selecionado um conjunto de 27 medidas para a análise estatística, distribuídas entre os níveis de classe e método.

No nível de classe, foram selecionadas 20 métricas:

*loc, cbo, cboModified, fanin, fanout, wmc, dit, noc, rfc, lcom, lcom\*, tcc, lcc, totalMethodsQty, totalFieldsQty, nosi, loopQty, comparisonsQty, maxNestedBlocksQty e uniqueWordsQty.*

No nível de método, foram selecionadas sete métricas:

*loc, wmc, parametersQty, methodsInvokedQty, loopQty, comparisonsQty e maxNestedBlocksQty.*

A seleção contemplou diferentes aspectos do código-fonte, como tamanho, acoplamento, complexidade, herança, coesão e características estruturais.

## 4.5 Processamento dos resultados

Para organizar e sintetizar os dados, foi desenvolvido um script em Python denominado:

analisarMetricas.py

O script utiliza bibliotecas da linguagem Python para leitura dos arquivos CSV, realização de cálculos estatísticos e gravação dos resultados processados.

Para cada métrica selecionada, foram calculadas as seguintes informações:

* Quantidade de observações válidas.  
* Média aritmética.  
* Mediana.  
* Valor mínimo.  
* Valor máximo.

Também foram identificados os registros que apresentaram valores máximos, preservando possíveis empates.

O processamento gerou dois arquivos principais:

| Arquivo | Conteúdo |
| :---: | :---: |
| resumo\_metricas.csv | Estatísticas descritivas das 27 métricas selecionadas |
| valores\_extremos.csv | Identificação das classes e métodos associados aos valores máximos |

Os arquivos processados foram armazenados no diretório resultados-metricas/analise-api.

## 4.6 Tratamento de valores especiais

Durante o processamento, foram identificados valores não finitos na métrica LCOM\*, além de valores \-1 nas métricas TCC e LCC.

Para compreender esses resultados, foi realizada uma inspeção do código-fonte da ferramenta CK, especificamente da implementação TightClassCohesion.java.

A investigação revelou que a ferramenta atribui intencionalmente o valor \-1 às métricas TCC e LCC quando uma classe não possui métodos visíveis, pois considera que essas medidas não apresentam um valor significativo nessa situação.

Também foi observado que o cálculo dessas métricas utiliza o número de conexões possíveis entre métodos como denominador, o que pode gerar resultados não finitos em determinadas condições.

Diante disso, o script de análise foi ajustado para desconsiderar valores não finitos e excluir o valor especial \-1 dos cálculos estatísticos de TCC e LCC.

Após esse tratamento, foram obtidas as seguintes quantidades de observações válidas:

| Métrica | Observações válidas |
| :---: | :---: |
| LCOM\* | 810 |
| TCC | 635 |
| LCC | 635 |

As demais métricas selecionadas apresentaram a quantidade de registros válidos correspondente ao seu nível de análise.

## 4.7 Identificação e inspeção dos valores extremos

Após a geração das estatísticas descritivas, foram examinadas classes e métodos que apresentaram valores elevados em métricas relacionadas ao tamanho, à complexidade e ao acoplamento.

No nível de método, foram selecionados para inspeção qualitativa:

* ObsValidator.validateHelper(), que apresentou o maior WMC entre os métodos analisados, com valor de 60\.  
* ORUR01Handler.parseObs(), que apresentou o maior LOC, com 221 linhas de código, além de WMC igual a 56\.

A inspeção foi realizada diretamente no código-fonte Java, observando características como estruturas condicionais, aninhamento, tratamento de exceções e responsabilidades concentradas em cada método.

# **5\. Resultados**

## 5.1 Resultados das métricas de classes

A Tabela 1 apresenta os resultados obtidos para as métricas selecionadas no nível de classe.

**Tabela 1 — Estatísticas descritivas das métricas de classes**

| Métrica | N | Média | Mediana | Mínimo | Máximo |
| :---: | :---: | :---: | :---: | :---: | :---: |
| LOC | 820 | 69,20 | 23,00 | 1 | 1305 |
| CBO | 820 | 6,49 | 4,00 | 0 | 62 |
| CBO Modified | 820 | 9,53 | 6,00 | 0 | 136 |
| Fan-in | 820 | 3,04 | 1,00 | 0 | 85 |
| Fan-out | 820 | 6,49 | 4,00 | 0 | 62 |
| WMC | 820 | 19,80 | 7,00 | 0 | 373 |
| DIT | 820 | 1,73 | 1,00 | 1 | 6 |
| NOC | 820 | 0,23 | 0,00 | 0 | 29 |
| RFC | 820 | 14,97 | 4,00 | 0 | 309 |
| LCOM | 820 | 146,11 | 3,00 | 0 | 11476 |
| LCOM\* | 810 | 0,40 | 0,33 | 0 | 1 |
| TCC | 635 | 0,00 | 0,00 | 0 | 0 |
| LCC | 635 | 0,00 | 0,00 | 0 | 0 |
| Total de métodos | 820 | 10,97 | 4,00 | 0 | 169 |
| Total de atributos | 820 | 2,87 | 1,00 | 0 | 203 |
| NOSI | 820 | 2,68 | 0,00 | 0 | 144 |
| Quantidade de laços | 820 | 1,03 | 0,00 | 0 | 34 |
| Quantidade de comparações | 820 | 3,64 | 0,00 | 0 | 122 |
| Aninhamento máximo | 820 | 1,22 | 1,00 | 0 | 8 |
| Palavras únicas | 820 | 80,67 | 55,00 | 2 | 852 |

*Fonte: elaboração própria, com base nos resultados produzidos pela CK e processados pelo script Python.*

*N representa a quantidade de observações válidas para cada métrica.*

### **5.1.1 Tamanho e complexidade das classes**

A métrica LOC apresentou média de **69,20 linhas** e mediana de **23 linhas**, enquanto o maior valor registrado foi de **1.305 linhas.**

A diferença entre média e mediana indica uma distribuição assimétrica, na qual uma parcela das classes possui tamanho consideravelmente superior ao da maioria. Um comportamento semelhante foi observado na métrica WMC, cuja **média foi de** **19,80** e a **mediana de 7,00**, com **valor máximo de 373\.**

Esses resultados sugerem que a complexidade medida pela ferramenta não está distribuída uniformemente entre as classes. Algumas concentram valores significativamente maiores e, por isso, constituem candidatas relevantes para inspeção.

### **5.1.2 Acoplamento e dependências**

A métrica CBO apresentou **média de 6,49** e **mediana de 4,00**, com **máximo de 62**. Já CBO Modified apresentou **média de 9,53** e **máximo de 136**. Essas medidas indicam diferenças na quantidade de relacionamentos identificados entre as classes. Também foram observados valores máximos expressivos para Fan-in (85), Fan-out (62) e RFC (309).

O acoplamento é relevante para a manutenção de software porque dependências entre componentes podem influenciar a compreensão do código e o impacto de alterações.

### **5.1.3 Herança e organização estrutural**

A métrica DIT apresentou **média de 1,73** e **mediana de 1,00**, com valor **máximo de 6**. Isso indica que a maior parte dos registros possui profundidade de herança relativamente baixa, embora existam hierarquias mais profundas.

A métrica NOC apresentou **mediana igual a zero** e **máximo de 29**, indicando que muitos componentes não possuem subclasses diretas identificadas pela ferramenta, enquanto alguns apresentam um número mais elevado.

### **5.1.4 Coesão das classes**

A métrica LCOM apresentou **média de 146,11** e **mediana de 3,00**, com valor **máximo de 11.476**. Essa diferença expressiva indica a presença de valores extremos que influenciam fortemente a média. A métrica LCOM\* apresentou **média de 0,40** e **mediana de 0,33**, considerando **810 observações válidas.**

Para TCC e LCC, após o tratamento de valores especiais e não finitos, permaneceram **635 observações válidas** em cada métrica. Ambas apresentaram **média, mediana, mínimo** e **máximo iguais a zero**.

## 5.2 Resultados das métricas de métodos

A Tabela 2 apresenta os resultados obtidos para as sete métricas selecionadas no nível de método.

**Tabela 2 — Estatísticas descritivas das métricas de métodos**

| Métrica | N | Média | Mediana | Mínimo | Máximo |
| :---: | :---: | :---: | :---: | :---: | :---: |
| LOC | 9008 | 5,74 | 3,00 | 1 | 221 |
| WMC | 9008 | 1,80 | 1,00 | 1 | 60 |
| Quantidade de parâmetros | 9008 | 1,05 | 1,00 | 0 | 18 |
| Métodos invocados | 9008 | 2,09 | 0,00 | 0 | 84 |
| Quantidade de laços | 9008 | 0,09 | 0,00 | 0 | 10 |
| Quantidade de comparações | 9008 | 0,33 | 0,00 | 0 | 32 |
| Aninhamento máximo | 9008 | 0,38 | 0,00 | 0 | 8 |

*Fonte: elaboração própria, com base nos resultados produzidos pela CK e processados pelo script Python.*

### **5.2.1 Tamanho e complexidade dos métodos**

No nível de método, LOC apresentou **média de 5,74 linhas** e **mediana de 3,00 linhas**, enquanto o **maior valor observado foi de 221**.Isso indica que, embora muitos métodos sejam relativamente curtos segundo a contagem da ferramenta, existem implementações consideravelmente maiores.

A métrica WMC apresentou **média de 1,80, mediana de 1,00** e **máximo de 60**. A diferença entre os valores típicos e o máximo sugere que determinados métodos concentram uma quantidade de estruturas de decisão superior à observada na maioria dos registros.

### **5.2.2 Parâmetros e chamadas de métodos**

A quantidade de parâmetros apresentou **média de 1,05** e **máximo de 18**. A métrica de métodos invocados apresentou **média de 2,09**, **mediana de zero** e **máximo de 84**. Esse resultado evidencia diferenças na quantidade de chamadas identificadas entre os métodos analisados, embora o número de invocações, isoladamente, não determine a qualidade de uma implementação.

### **5.2.3 Estruturas de controle e aninhamento**

As métricas relacionadas a laços, comparações e aninhamento apresentaram medianas iguais a zero. Isso indica que pelo menos metade dos registros possui valor zero nessas medidas, conforme a contagem realizada pela ferramenta.

Entretanto, os **valores máximos de 10 laços**, **32 comparações** e **oito níveis de aninhamento** mostram que existem métodos com estruturas de controle mais elaboradas.

5.3 Síntese dos resultados quantitativos

A análise estatística revelou diferenças expressivas entre os valores médios, medianos e máximos de diversas métricas, principalmente LOC, WMC e LCOM. De maneira geral, os resultados indicam que parte dos componentes concentra valores mais elevados de tamanho, complexidade e relacionamentos estruturais.

Esse comportamento justifica a realização de uma análise complementar dos valores extremos, pois a interpretação de métricas deve considerar não apenas os números, mas também o contexto de implementação.

# **6\. Identificação e análise dos valores extremos**

Após a coleta e o processamento das métricas, foram identificadas classes e métodos que apresentaram valores máximos em indicadores relacionados ao tamanho, à complexidade e ao acoplamento.

## 6.1 Classes com valores extremos

A Tabela 3 apresenta algumas das classes que se destacaram nas métricas analisadas.

**Tabela 3 — Classes com valores máximos em métricas selecionadas**

| Métrica | Classe | Valor máximo |
| :---: | :---: | :---: |
| LOC | HibernateConceptDAO | 1.305 |
| CBO | Context | 62 |
| CBO Modified | Context | 136 |
| Fan-in | User | 85 |
| Fan-out | Context | 62 |
| WMC | OpenmrsUtil | 373 |

*Fonte: elaboração própria, com base nos resultados da ferramenta CK.*

### **6.1.1 Classe HibernateConceptDAO — maior LOC**

A classe org.openmrs.api.db.hibernate.HibernateConceptDAO apresentou o maior valor de LOC entre os registros analisados, com **1.305 linhas de código** segundo a contagem da CK. Esse resultado indica que a classe possui uma implementação extensa em comparação aos demais componentes do escopo analisado.

Por se tratar de uma classe de acesso a dados, seu tamanho pode estar relacionado à quantidade de operações necessárias para manipular informações de conceitos no sistema.

### **6.1.2 Classe Context — maior acoplamento**

A classe org.openmrs.api.context.Context apresentou os maiores valores de CBO (62), CBO Modified (136) e Fan-out (62). Esses resultados indicam uma quantidade elevada de relacionamentos identificados pela ferramenta entre essa classe e outros componentes do sistema.

Considerando sua função de gerenciamento e disponibilização de informações do contexto da aplicação, a presença de numerosas dependências pode estar associada ao seu papel central na arquitetura.

### **6.1.3 Classe User — maior Fan-in**

A classe org.openmrs.User apresentou o maior valor de Fan-in, com 85\. Esse resultado indica que a classe possui um número elevado de dependências de entrada, conforme a definição utilizada pela CK.

Por representar informações de usuários da plataforma, é plausível que seja utilizada por diferentes partes do sistema.

### **6.1.4 Classe OpenmrsUtil — maior WMC**

A classe org.openmrs.util.OpenmrsUtil apresentou o maior valor de WMC no nível de classe, com 373\. Esse resultado destaca a classe como um componente relevante para investigação de complexidade.

Como classes utilitárias podem reunir diversas operações, o valor elevado pode estar associado à quantidade e à complexidade dos métodos implementados.

## 6.2 Métodos com valores extremos

A Tabela 4 apresenta os métodos destacados pelas métricas LOC e WMC.

**Tabela 4 — Métodos com maiores valores de LOC e WMC**

| Métrica | Método | Valor |
| :---: | :---: | :---: |
| WMC | ObsValidator.validateHelper() | 60 |
| WMC | ORUR01Handler.parseObs() | 56 |
| WMC | NaturalStrings.compareNatural() | 49 |
| LOC | ORUR01Handler.parseObs() | 221 |
| LOC | ConceptValidatorChangeSet.validateAndCleanUpConcepts() | 154 |
| LOC | NaturalStrings.compareNatural() | 146 |

*Fonte: elaboração própria, com base nos resultados da ferramenta CK.*

Entre esses componentes, foram selecionados os métodos validateHelper() e parseObs() para inspeção qualitativa, por apresentarem os maiores valores de WMC e LOC, respectivamente.

## 6.3 Análise qualitativa do método ObsValidator.validateHelper()

O método validateHelper(), pertencente à classe org.openmrs.validator.ObsValidator, apresentou o maior WMC entre os métodos analisados, com valor de 60, além de LOC igual a 130\. 

A inspeção do código-fonte revelou diversas estruturas condicionais, expressões booleanas compostas e condicionais aninhadas, utilizadas para verificar campos obrigatórios, tipos de dados, valores numéricos e a consistência de observações agrupadas.

O método também realiza validação recursiva dos membros de grupos de observações. Embora essa abordagem esteja relacionada à estrutura hierárquica dos dados, ela acrescenta aspectos que precisam ser considerados durante a compreensão e os testes do código.

Esses resultados indicam que o método é um candidato relevante para investigação de capacidade de manutenção e testabilidade, especialmente devido à quantidade de caminhos de execução e regras de validação concentradas em sua implementação.

## 6.4 Análise qualitativa do método ORUR01Handler.parseObs()

O método parseObs(), pertencente à classe org.openmrs.hl7.handler.ORUR01Handler, apresentou o maior valor de LOC entre os métodos analisados, com 221 linhas de código, além do segundo maior WMC, com valor de 56\.

O método é responsável por interpretar informações de observações presentes em mensagens HL7 e convertê-las em objetos Obs, utilizados pelo OpenMRS para representar observações clínicas.

A inspeção do código-fonte identificou uma extensa sequência de estruturas condicionais responsáveis pelo tratamento de diferentes tipos de dados HL7, incluindo valores numéricos, codificados, textuais e temporais.

O método também contém condicionais aninhadas, tratamento de exceções e verificações de consistência dos dados recebidos. Além disso, concentra operações de obtenção de conceitos, inicialização de observações, processamento de comentários e conversão de valores. 

Essas características ajudam a explicar os valores elevados de tamanho e complexidade identificados pela CK.Portanto, o método constitui um candidato relevante para investigação de capacidade de manutenção e testabilidade. 

## 6.5 Discussão dos resultados

A análise dos valores extremos permitiu identificar componentes com características estruturais distintas.

No nível de classe, destacaram-se componentes relacionados ao acesso a dados, ao contexto da aplicação, à representação de usuários e à disponibilização de funcionalidades utilitárias.

No nível de método, os maiores valores de complexidade e tamanho foram observados em implementações que concentram regras de validação e processamento de informações.

A inspeção qualitativa dos métodos selecionados mostrou que os valores elevados de LOC e WMC estão associados à presença de numerosas estruturas condicionais, verificações e caminhos de execução. Esses resultados demonstram a importância de combinar a coleta automatizada de métricas com a leitura do código-fonte.

# **7\. Dificuldades e limitações encontradas**

Durante a realização da atividade, foram identificados desafios relacionados à preparação da ferramenta CK, à organização dos resultados, ao tratamento de valores especiais e à interpretação das métricas coletadas.

Essas situações exigiram procedimentos adicionais de verificação e contribuíram para uma melhor compreensão das limitações da análise estática de software.

# **8\. Conclusão e aprendizados**

Um dos principais aprendizados da atividade foi compreender que métricas de software não devem ser interpretadas isoladamente. Valores elevados podem indicar componentes que merecem investigação, mas não constituem, por si só, evidências de defeitos ou de necessidade obrigatória de refatoração.

Outro aprendizado relevante esteve relacionado ao tratamento dos resultados produzidos pela ferramenta. A identificação de valores não finitos e de valores especiais nas métricas de coesão demonstrou a importância de conhecer as particularidades da implementação utilizada.

Além disso, a atividade proporcionou experiência prática com ferramentas de análise estática, execução de aplicações Java, processamento de arquivos CSV, automatização de cálculos e interpretação de indicadores quantitativos.

Os resultados obtidos podem servir como ponto de partida para investigações futuras sobre manutenibilidade, complexidade e organização estrutural do OpenMRS Core.

# **9\. Arquivos Produzidos**

Durante a atividade, foram produzidos e utilizados os seguintes arquivos:

| Arquivo | Descrição |
| :---: | :---: |
| class.csv | Resultados brutos das métricas de classes |
| method.csv | Resultados brutos das métricas de métodos |
| analisarMetricas.py | Script Python utilizado no processamento estatístico |
| resumo\_metricas.csv | Estatísticas descritivas das métricas selecionadas |
| valores\_extremos.csv | Identificação dos componentes com valores máximos |

Os arquivos brutos foram mantidos separadamente dos resultados processados, permitindo verificar os dados originais e reproduzir os cálculos.

