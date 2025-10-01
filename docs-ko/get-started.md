---
sidebar_position: 5
---

# 시작하기

:::note
Quarkus를 사용하는 경우 [Quarkus 통합](/tutorials/quarkus-integration/)을 참조하세요.

Spring Boot를 사용하는 경우 [Spring Boot 통합](/tutorials/spring-boot-integration)을 참조하세요.

Helidon을 사용하는 경우 [Helidon 통합](/tutorials/helidon-integration)을 참조하세요.
:::

LangChain4j는 많은 [LLM 제공자](/integrations/language-models/),
[임베딩/벡터 스토어](/integrations/embedding-stores) 등과의 통합을 제공합니다.
각 통합에는 자체 Maven 의존성이 있습니다.

최소 지원 JDK 버전은 17입니다.

예를 들어, OpenAI 의존성을 가져와 보겠습니다:

- Maven의 경우 `pom.xml`에:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

고수준 [AI Services](/tutorials/ai-services) API를 사용하려면
다음 의존성도 추가해야 합니다:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j</artifactId>
    <version>1.6.0</version>
</dependency>
```

- Gradle의 경우 `build.gradle`에:
```groovy
implementation 'dev.langchain4j:langchain4j-open-ai:1.6.0'
implementation 'dev.langchain4j:langchain4j:1.6.0'
```

<details>
<summary>Bill of Materials (BOM)</summary>

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>1.6.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

:::note
`langchain4j-bom`은 항상 모든 LangChain4j 모듈의 최신 버전을 포함합니다.
:::

:::note
`langchain4j-bom` 버전은 `1.6.0`이지만,
많은 모듈이 여전히 `1.6.0-beta12` 버전을 사용하고 있으므로
이러한 모듈에 대해 향후 변경사항이 있을 수 있습니다.
:::
</details>

<details>
<summary>SNAPSHOT 의존성 (최신 기능)</summary>

공식 릴리스 전에 최신 기능을 테스트하려면
최신 `SNAPSHOT` 의존성을 사용할 수 있습니다:
```xml
<repositories>
  <repository>
    <name>Central Portal Snapshots</name>
    <id>central-portal-snapshots</id>
    <url>https://central.sonatype.com/repository/maven-snapshots/</url>
    <releases>
      <enabled>false</enabled>
    </releases>
    <snapshots>
      <enabled>true</enabled>
    </snapshots>
  </repository>
</repositories>

<dependencies>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j</artifactId>
        <version>1.7.0-SNAPSHOT</version>
    </dependency>
</dependencies>
```
</details>

그런 다음 OpenAI API 키를 가져옵니다.
공개적으로 노출될 위험을 줄이기 위해 API 키를 환경 변수에 저장하는 것이 좋습니다.
```java
String apiKey = System.getenv("OPENAI_API_KEY");
```

<details>
<summary>API 키가 없다면?</summary>

OpenAI API 키가 없어도 걱정하지 마세요.
데모 목적으로 무료로 제공하는 `demo` 키를 임시로 사용할 수 있습니다.
`demo` 키를 사용할 때는 OpenAI API에 대한 모든 요청이 우리 프록시를 통해 전송되며,
프록시에서 실제 키를 삽입한 후 OpenAI API로 요청을 전달합니다.
우리는 어떠한 방식으로도 데이터를 수집하거나 사용하지 않습니다.
`demo` 키는 할당량이 있고 `gpt-4o-mini` 모델로 제한되며 데모 목적으로만 사용해야 합니다.

```java
OpenAiChatModel model = OpenAiChatModel.builder()
    .baseUrl("http://langchain4j.dev/demo/openai/v1")
    .apiKey("demo")
    .modelName("gpt-4o-mini")
    .build();
```
</details>

키를 설정한 후 `OpenAiChatModel` 인스턴스를 생성해 보겠습니다:
```java
OpenAiChatModel model = OpenAiChatModel.builder()
    .apiKey(apiKey)
    .modelName("gpt-4o-mini")
    .build();
```
이제 대화를 시작할 차례입니다!
```java
String answer = model.chat("'Hello World'라고 말해주세요");
System.out.println(answer); // Hello World
```
