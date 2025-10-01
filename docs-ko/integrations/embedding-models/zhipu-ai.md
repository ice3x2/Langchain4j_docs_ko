---
sidebar_position: 21
---

# Zhipu AI

[Zhipu AI](https://www.zhipuai.cn/)는 텍스트 생성, 텍스트 임베딩, 이미지 생성 등의 모델 서비스를 제공하는 플랫폼입니다.
자세한 내용은 [Zhipu AI Open Platform](https://open.bigmodel.cn/)을 참조하세요.
LangChain4j는 [HTTP 엔드포인트](https://bigmodel.cn/dev/api/normal-model/glm-4)를 사용하여 Zhipu AI와 통합됩니다. HTTP 엔드포인트에서 공식 SDK로의 마이그레이션을 고려 중이며 도움을 주시면 감사하겠습니다!

## Maven 의존성

일반 Java 또는 Spring Boot 애플리케이션에서 LangChain4j와 함께 Zhipu AI를 사용할 수 있습니다.

### 일반 Java

:::note
`1.0.0-alpha1`부터 `langchain4j-zhipu-ai`는 `langchain4j-community`로 이전되었으며
`langchain4j-community-zhipu-ai`로 이름이 변경되었습니다
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-zhipu-ai</artifactId>
    <version>${previous version here}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-zhipu-ai</artifactId>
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

- `ZhipuAiEmbeddingModel`


## 예제

- [ZhipuAiEmbeddingModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-zhipu-ai/src/test/java/dev/langchain4j/community/model/zhipu/ZhipuAiEmbeddingModelIT.java)
