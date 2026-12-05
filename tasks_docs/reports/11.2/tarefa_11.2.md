# 11.2 \- Gerar e executar os testes

## Guilherme Noronha

# 1\. Objetivos da tarefa

	Gerar testes automáticos para as classes definidas na tarefa 11.1, executá-los com JUnit e registrar quantos foram gerados, quantos passaram e quantos falharam. De modo geral, essa tarefa produz o material-base da seção 11, permitindo que mutação e cobertura (tarefa 11.3) sejam calculadas sobre estas suítes. Ademais, as falhas encontradas aqui são o ponto de partida da análise de *bugs* na tarefa 11.4.

# 2\. Contexto e decisões anteriores

	A tarefa 11.1 estabeleceu o *EvoSuite 1.2.0* como ferramenta de geração dos testes. O *Randoop 4.3.3*  também foi avaliado e funciona com o *classpath* completo e Java 17, mas produz milhares de testes *flaky* devido  a UUIDs aleatórios do OpenMRS e não fornece medidas de cobertura. O EvoSuite gera suítes menores, já acompanhadas de cobertura e *mutation score*, que são exatamente os materiais que fundamentam as tarefas seguintes.  
	A principal limitação conhecida é que o *EvoSuite 1.2.0*, de 2021, não possui compatibilidade com Java 17 devido ao sistema de módulos, e no Java 11 não consegue ler as classes *multi-release* em bytecode 21 presentes nas dependências atuais do projeto. Nesse contexto, a configuração viável encontrada (e adotada) é **Java 11 com *classpath* restrito às classes compiladas do próprio projeto**.

# 3\. Configuração do ambiente

	O projeto permanece compilado com Java 17\. Um JDK 11 (*Temurin*) foi instalado apenas para a geração dos testes utilizando o EvoSuite. Antes de iniciar, mvn \-pl api \-DskipTests install foi executado com sucesso para garantir que api/target/classes estivesse atualizado.  
	A integração com o Maven foi feita utilizando um perfil evosuite em api/pom.xml, que acrescenta api/evosuite-tests como diretório de fonte de teste e limita a execução a \*\*/\*\_ESTest.java. Dessa forma, as suítes geradas são executadas juntamente aos testes do projeto, sem que seja necessário um *runner* à parte. A tabela a seguir (Tabela 1\) apresenta um resumo das ferramentas realizadas – com versões especificadas – e do modo geração dos testes.

| Parâmetro | Valor |
| :---- | :---- |
| Ferramenta | EvoSuite 1.2.0 (tools/evosuite/evosuite-1.2.0.jar) |
| JVM | Java 11 (Temurin) |
| Classpath de geração | somente api/target/classes |
| Orçamento (*Budget*) por classe | 60 s (\-Dsearch\_budget=60) |
| *Seed* | 20261128 |
| Paralelismo | 4 processos |
| *Timeout* por processo | 240 s |
| Diretório de saída | api/evosuite-tests |
| Relatórios | tasks\_docs/reports/11.2/evosuite-report (Por enquanto, existe apenas na branch *testes*) |

***Tabela 1\. Resumo de ferramentas, métodos e localização dos resultados.***

# 4\. Metodologia

## 4.1 Seleção das classes

	Foram selecionadas **38 classes** concretas do pacote org.openmrs, a partir de métricas coletadas com o *plugin* CK na tarefa 10.1.a. O critério foi cruzar pelo menos um dos limites de classe “ruim”: cbo \>= 16, wmc \>= 52 ou lcom \>= 186. Todas têm *.class* em api/target/classes e nenhuma é abstrata. A lista completa com loc, cbo, wmc e lcom fica em tasks\_docs/reports/11.2/classes\_selecionadas.csv.

## 4.2 Piloto

	Antes de escalar, o ciclo foi validado com duas classes: Visit e Condition. O EvoSuite gerou 30 testes para Visit e 47 para Condition. Após correção de alguns erros de execução relacionados ao tratamento de exceções, a suíte passou com 74 testes, zero falhas e zero erros. Esse processo permitiu validar o fluxo de: geração, filtração, compilação e execução.

## 4.3 Geração em escala

O script generate\_tests.py percorreu as 38 classes com quatro *workers*, gravando um log individual por classe e um diretório de estatísticas por classe. O tempo total foi de 2.756 segundos, cerca de 46 minutos, com média de 78,5 segundos por classe. O orçamento de busca é de 60 segundos. O tempo adicional vai para análise de classpath, geração de asserções e compilação dos testes.

**Resultado:** 35 classes geraram suíte e 3 falharam. Foram produzidos 2.185 testes brutos.

## 4.4 Filtragem dos artefatos de *classpath*

Como a geração roda sem as dependências, sempre que a classe sob teste chama código de Spring, Hibernate, Commons ou OpenmrsUtil, o EvoSuite registra o NoClassDefFoundError resultante como comportamento esperado. Na execução com o *classpath* completo do Maven, a exceção não acontece e o teste falha.  
O script filter\_generated\_tests.py remove esses testes e registra cada remoção. Ele cobre dois formatos emitidos pelo gerador: testes de exceção não declarada, marcados com // Undeclared exception\!, e testes de exceção declarada, com fail("Expecting exception: NoClassDefFoundError") seguido de catch(NoClassDefFoundError e).  
O segundo formato só apareceu na primeira execução da suíte completa, com oito casos adicionais (cinco falhas e três erros no Cohort), onde NullPointerException e NumberFormatException não eram capturadas pelo *catch*. Ao todo, 216 testes foram removidos, distribuídos em 27 classes. Nenhuma referência a NoClassDefFoundError permaneceu nas suítes finais.

## 4.5 Execução final

	Com as 35 suítes filtradas, a execução com feita com:

mvn \-pl api \-Pevosuite \-Dtest=’\*\_ESTest’ \-Dformatter.skip=true test

sob java 11\. O resultado foi BUILD SUCCESS, com 1.969 testes executados, nenhuma falha, nenhum erro e nenhum teste ignorado, em cerca de 5 segundos. A compilação prévia reuniu 459 arquivos de teste.

# 5\. Resultados

| Item | Valor |
| :---- | :---- |
| Classes processadas | 38 |
| Suítes geradas | 35 |
| Falhas de geração | 3 |
| Testes gerados (bruto) | 2.185 |
| Testes descartados | 216 |
| Testes executados | 1.969 |
| Testes aprovados | 1.969 |
| Testes com falha | 0 |
| Erros de execução | 0 |
| Cobertura média relatada | 82,2% |

***Tabela 2\. Resumo dos resultados.***

# 6\. Artefatos

| Artefato | Conteúdo/Propósito |
| :---- | :---- |
| classes.txt, classes\_selecionadas.csv | Escopo e métricas das 38 classes. |
| scripts/generate\_tests.py | Geração em escala com 4 *workers*. |
| scripts/filter\_generated\_tests.py | Remoção e log dos artefatos de *classpath*. |
| scripts/consolidate\_results.py | Consolidação dos números por classe. |
| resultados\_geracao.csv | Status, tempo e causa das falhas por geração. |
| resultados\_execucao.csv | Contagens e cobertura por classe. |
| resultados\_piloto.csv | Números do piloto. |
| logs/geracao/\*.log | Um log por classe, incluindo as tentativas de recuperação. |
| logs/geracao/testes\_descartados.csv | 216 remoções com a classe ausente identificada. |
| logs/execucao/piloto.log, execucao-final.log | Saída integral das execuções JUnit. |
| evosuite-report/\<Classe\>/statistics.csv | Cobertura por classe. |

***Tabela 3\. Artefatos produzidos.***

# 7\. Dificuldades e aprendizados

A dificuldade que mais consumiu tempo foi a diferença entre o *classpath* de geração e o de execução. O EvoSuite 1.2.0 só funciona com as classes do projeto, mas é justamente essa ausência de dependências que faz com que ele grave exceções inexistentes quando os testes rodam no Maven. O piloto mostrou três casos. A suíte completa revelou um segundo formato de teste que o filtro não cobria, com mais oito casos. A lição é que a validação precisa acontecer no *classpath* de execução, não apenas na saída do gerador.  
A segunda dificuldade foi o limite da ferramenta em classes que dependem de Spring ou Hibernate. Mesmo *classpaths* intermediários, com apenas as bibliotecas necessárias, falharam em erros de análise de bytecode e de comunicação RMI. As três classes afetadas ficaram sem suíte e isso está registrado; forçar a geração com outra configuração produziria testes inválidos.  
Por fim, o volume de testes não se traduz diretamente em qualidade. As suítes variam de 20 a 139 testes e a cobertura média é de 82,2%, mas isso reflete o critério de busca do EvoSuite e a natureza de cada classe, não um esforço de teste manual. A tabela por classe permite levar essa informação para a tarefa 11.4 e cruzá-la com as métricas da seção 10\.