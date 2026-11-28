# 11.1 \- Escolher ferramenta e escopo de testes

Filipe Costa

# 1\. Objetivo da tarefa

Descobrir qual ferramenta de geração automática de testes funciona no OpenMRS e em quais pacotes do módulo `api`, registrando os erros de cada tentativa, antes que as tarefas seguintes da seção 11 dependam dessa escolha.

# 2\. Ferramentas avaliadas

Esta tarefa testa ferramentas de geração automática de testes para definir qual delas funciona no OpenMRS e em que parte do código. Ambas partem do bytecode já compilado e produzem classes JUnit, mas com estratégias diferentes.

O **Randoop** gera testes por *feedback* aleatório: ele monta sequências de chamadas, executa cada uma e, conforme o resultado, descarta a sequência ou a usa como base para novas. As sequências que terminam bem viram testes de regressão, com asserções sobre os valores observados; as que lançam exceções inesperadas viram testes de erro. Não há objetivo de cobertura, então o volume gerado depende do tempo dado.

O **EvoSuite** usa um algoritmo genético guiado por critérios de cobertura (linha, *branch*, exceção, mutação fraca, saída de método, entre outros). Ele evolui uma população de suítes até esgotar o tempo, minimiza o resultado e só então gera as asserções. A saída é uma suíte pequena por classe, acompanhada dos percentuais de cobertura e do *mutation score*.

As duas são executadas por linha de comando, recebendo a classe-alvo e o classpath do projeto. O Randoop foi usado na versão 4.3.3 e o EvoSuite na 1.2.0, que é a última lançada.

# 3\. Execução

## 3.1 Ambiente e preparação

Os testes foram feitos no *fork* do openmrs-core, na *branch* `testes`, a partir da tag 2.7.6, com Maven 3.10.0 e Java 17 (Temurin), que é o ambiente definido na tarefa 11.0. Antes de tudo, foi preciso compilar o módulo e extrair o classpath:

`mvn -pl api -DskipTests install`

`mvn -pl api dependency:build-classpath -Dmdep.outputFile=cp.txt`

Vale registrar que, embora o projeto seja construído com Java 17, as classes do `api` são geradas em bytecode de Java 8 (*major version* 52), o que foi verificado com `javap -verbose`. Foi isso que permitiu testar o EvoSuite em uma JVM mais antiga.

## 3.2 Classes escolhidas

As classes vieram das métricas do CK coletadas na tarefa 10.1.a. Considerando apenas as 632 classes de `api/src/main`, tomei como valor ruim o décimo pior percentil de cada métrica (`cbo` a partir de 16, `wmc` a partir de 52 e `lcom` a partir de 186\) e procurei classes pequenas, entre 40 e 200 linhas, que cruzassem esses limites.

| Classe | loc | cbo | wmc | lcom | Motivo da escolha |
| :---- | :---- | :---- | :---- | :---- | :---- |
| `org.openmrs.Visit` | 90 | 22 | 26 | 220 | Classe de domínio pequena, com `cbo` e `lcom` acima do limite. |
| `org.openmrs.Condition` | 144 | 22 | 38 | 346 | Mesmo perfil, com mais ramificações e o maior `lcom` das duas. |
| `org.openmrs.api.impl.VisitServiceImpl` | 173 | 21 | 52 | 250 | Pior classe pequena da camada de serviço; usada só para testar o alcance da ferramenta. |

## 3.3 Tentativas e erros

A tabela abaixo registra cada tentativa na ordem em que foi feita. Os logs completos de cada execução acompanham esta entrega.

| \# | Ferramenta | Java | Classpath | Resultado |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Randoop 4.3.3 | 17 | Completo (`cp.txt`) | **Funcionou.** 1.995 testes para a `Visit` e 2.303 para a `Condition`, mas com testes *flaky*. |
| 2 | EvoSuite 1.2.0 | 17 | Completo | **Falhou.** `IllegalArgumentException: A classpath element should either be a jar or a folder`. O classpath do Maven traz um arquivo `.pom`, que a ferramenta recusa. |
| 3 | EvoSuite 1.2.0 | 17 | Sem o `.pom` | **Falhou.** `InaccessibleObjectException` e `ConversionException: No converter available`, com a mensagem `module java.base does not "opens" java.util`. |
| 4 | EvoSuite 1.2.0 | 17 com `--add-opens` | Sem o `.pom` | **Falhou.** Erro idêntico ao anterior: a pilha mostra `ClientNodeImpl`, ou seja, a falha ocorre no processo *Client*, que o EvoSuite inicia por conta própria e que não herda as opções da linha de comando. |
| 5 | EvoSuite 1.2.0 | 11 | Sem o `.pom` | **Falhou.** `Unsupported class file major version 65`. Alguma dependência traz classes em Java 21, que o leitor de bytecode do EvoSuite 1.2.0 não interpreta. |
| 6 | EvoSuite 1.2.0 | 11 | Só `api/target/classes` | **Funcionou.** 31 testes para a `Visit` e 44 para a `Condition`. |

As falhas do EvoSuite têm uma causa comum: a versão 1.2.0 é de 2021 e espera um ambiente da época do Java 8 e do Java 11\. No Java 17, o sistema de módulos bloqueia a reflexão que a ferramenta usa para ler classes internas do JDK, e a tentativa de liberar esse acesso não resolve, porque o erro acontece no processo filho. No Java 11, o problema passa a ser o oposto: as dependências do OpenMRS, mais novas, trazem bytecode que a ferramenta não consegue ler. A combinação que funciona é Java 11 com o classpath limitado às classes do próprio projeto.

Já o Randoop funcionou na primeira tentativa, no Java 17 e com o classpath completo. Em compensação, a própria ferramenta avisou que gerou testes *flaky*. A causa aparece nas falhas relatadas: o OpenMRS atribui um UUID aleatório a cada objeto, e o `toString()` inclui esse UUID e o *hash code*. O Randoop grava o valor observado na primeira execução como asserção, e ele não se repete na seguinte. Não é um defeito do sistema, mas exige tratamento para que a suíte seja utilizável.

# 4\. Comparação dos resultados

| Critério | Randoop 4.3.3 | EvoSuite 1.2.0 |
| :---- | :---- | :---- |
| Versão do Java | 17 (a mesma do projeto) | 11 (não funciona no 17\) |
| Classpath | Completo, sem ajustes relevantes | Apenas as classes do projeto |
| Testes gerados (`Visit`) | 1.995 | 31 |
| Testes gerados (`Condition`) | 2.303 | 44 |
| Cobertura relatada | Não informa | `Visit`: 100% de linha e 96% de *branch*; `Condition`: 80% e 39% |
| *Mutation score* | Não informa | 83% na `Visit` e 28% na `Condition` |
| Determinismo | Gera testes *flaky* | Estável nas execuções feitas |
| Tamanho da saída | Cerca de 700 KB por arquivo, em 5 arquivos | Um arquivo por classe, de poucos KB |

A diferença de volume é grande, mas o que separa as ferramentas é o tipo de resultado. O Randoop entrega milhares de testes sem nenhuma medida de qualidade, e parte deles não reexecuta de forma estável. O EvoSuite entrega poucas dezenas de testes acompanhados de cobertura e *mutation score*, que são exatamente os números pedidos nas tarefas seguintes da seção 11\.

# 5\. Ferramenta escolhida

A escolha é o **EvoSuite 1.2.0**, executado com Java 11 e com o classpath restrito às classes do projeto. O motivo principal é que ele já fornece cobertura e *mutation score* por classe, que são a base das tarefas 11.3 e 11.4, e gera suítes pequenas o bastante para serem lidas e discutidas. O custo é usar um JDK diferente do restante do projeto, o que é aceitável porque o bytecode do OpenMRS é compatível com o Java 8\.

O Randoop fica como ferramenta complementar. Ele é a única das duas que funciona com o classpath completo e no Java 17, então é a alternativa para classes que dependam de Spring e Hibernate. Se for usado, será preciso lidar com os testes *flaky*, descartando-os na geração ou removendo as asserções sobre UUID e *hash code*.

# 6\. Escopo definido

Como o EvoSuite só funciona sem as dependências, o escopo precisa ficar nas classes que não dependem delas em tempo de execução. Para verificar isso, rodei a ferramenta também na `VisitServiceImpl`, da camada de serviço. Ela gerou 45 testes, mas com 50% de cobertura e *mutation score* de 5%, e o log acusou `Could not initialize org.openmrs.api.context.Context` e `ValidateUtil`, por falta das classes do Spring. Na prática, os testes apenas provocam exceções, sem verificar comportamento. Os números das classes de domínio, com 83% e 28% de *mutation score*, mostram a diferença.

Assim, o escopo definido é o pacote `org.openmrs`, o pacote de domínio, com 116 classes. Além de ser onde a ferramenta funciona, ele é um alvo coerente com a seção 10: 34% das suas classes cruzam algum dos limites de métrica ruim do CK, o que dá material para a análise entre métricas e testes da tarefa 11.4. As classes `Visit` e `Condition` já testadas pertencem a ele.

Ficam fora do escopo, por ora, os pacotes `org.openmrs.api.impl` e `org.openmrs.api.db.hibernate`, que concentram as piores métricas do módulo (57% e 43% de classes ruins) mas dependem de Spring e Hibernate. Uma possibilidade ainda não testada é montar um classpath intermediário, com as poucas bibliotecas necessárias e sem as que têm bytecode mais novo, o que permitiria alcançar essa camada; se a tarefa 11.2 precisar dela, vale a tentativa antes de recorrer ao Randoop.

# 7\. Dificuldades e Aprendizados

A maior dificuldade foi que nenhuma das mensagens de erro do EvoSuite apontava a causa real. O primeiro erro reclamava do formato de uma entrada do classpath; o segundo, de um conversor de XML ausente; o terceiro, de uma versão de arquivo de classe. Só olhando a pilha de chamadas dava para perceber que a raiz era sempre a mesma: a idade da ferramenta em relação ao ambiente. Também levou tempo entender por que as opções `--add-opens` não surtiram efeito, já que o EvoSuite inicia um segundo processo que não as recebe.

Como aprendizado, a compatibilidade de versões é o fator que decide se esse tipo de ferramenta é utilizável, e vale verificá-la antes de planejar o resto do trabalho, que foi justamente a razão de esta tarefa existir. Outro ponto é que o número de testes gerados não diz quase nada sobre a qualidade da suíte: as 44 unidades do EvoSuite para a `Condition` vêm com 71% de cobertura medida, enquanto os 2.303 testes do Randoop para a mesma classe não trazem nenhuma medida e incluem asserções que não se sustentam numa segunda execução. Por fim, ficou claro que o resultado depende tanto da classe quanto da ferramenta: a mesma configuração que rendeu 83% de *mutation score* na `Visit` rendeu 28% na `Condition` e 5% na `VisitServiceImpl`.