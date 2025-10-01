---
sidebar_position: 4
---

# ChatGLM

https://github.com/THUDM/ChatGLM-6B

ChatGLM은 칭화대학에서 발표한 오픈 이중 언어 대화 언어 모델입니다.

ChatGLM2, ChatGLM3 및 GLM4의 경우, API가 OpenAI와 호환됩니다. `langchain4j-zhipu-ai`를 참조하거나 `langchain4j-open-ai`를 사용할 수 있습니다.

## Maven 의존성

:::note
`1.0.0-alpha1`부터 `langchain4j-chatglm`은 `langchain4j-community`로 이전되었으며 `langchain4j-community-chatglm`으로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-chatglm</artifactId>
    <version>${previous version here}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-chatglm</artifactId>
    <version>${latest version here}</version>
</dependency>
```

또는 BOM을 사용하여 의존성을 일관성 있게 관리할 수 있습니다:

```xml
<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${latest version here}</version>
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```


## API

다음 코드를 사용하여 `ChatGlmChatModel`을 인스턴스화할 수 있습니다:

```java
ChatModel model = ChatGlmChatModel.builder()
        .baseUrl(System.getenv("CHATGLM_BASE_URL"))
        .logRequests(true)
        .logResponses(true)
        .build();
```

이제 일반 `ChatModel`처럼 사용할 수 있습니다.

:::note
`ChatGlmChatModel`은 함수 호출 및 구조화된 출력을 지원하지 않습니다. [index](index.md) 참조
:::

## 예제

- [ChatGlmChatModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-chatglm/src/test/java/dev/langchain4j/community/model/chatglm/ChatGlmChatModelIT.java)
