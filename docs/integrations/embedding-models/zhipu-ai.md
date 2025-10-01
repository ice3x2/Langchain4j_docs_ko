---
sidebar_position: 21
---

# Zhipu AI

[Zhipu AI](https://www.zhipuai.cn/)는 텍스트 생성, 텍스트 임베딩, 이미지 생성 등의 모델 서비스를 제공하는 플랫폼입니다.
자세한 내용은 [Zhipu AI Open Platform](https://open.bigmodel.cn/)을 참조하세요.
LangChain4j는 [HTTP 엔드포인트](https://bigmodel.cn/dev/api/normal-model/glm-4)를 사용하여 Zhipu AI와 통합됩니다. HTTP 엔드포인트에서 공식 SDK로의 마이그레이션을 고려 중이며 도움을 주시면 감사하겠습니다!

## Maven 의존성

일반 Java 또는 Spring Boot 애플리케이션에서 LangChain4j와 함께 Zhipu AI를 사용할 수 있습니다.

### 일반 Java 프로젝트

:::note
`1.0.0-alpha1` 버전부터 `langchain4j-zhipu-ai`는 `langchain4j-community` 리포지토리로 이전되었으며,
아티팩트 이름이 `langchain4j-community-zhipu-ai`로 변경되었습니다.
:::

`1.0.0-alpha1` 이전 버전:

```xml
<!-- 이전 버전 사용 시 -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-zhipu-ai</artifactId>
    <version>${previous version here}</version>  <!-- 이전 버전으로 교체 -->
</dependency>
```

`1.0.0-alpha1` 이후 버전:

```xml
<!-- 최신 버전 사용 시 -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-zhipu-ai</artifactId>
    <version>${latest version here}</version>  <!-- 최신 버전으로 교체 -->
</dependency>
```

또는 BOM(Bill of Materials)을 사용하여 의존성을 일관성 있게 관리할 수 있습니다:

```xml
<!-- BOM을 사용한 의존성 관리 -->
<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${latest version here}</version>  <!-- 최신 버전으로 교체 -->
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```

## API 클래스

Zhipu AI 통합에서 사용할 수 있는 주요 클래스:

- `ZhipuAiEmbeddingModel` - 텍스트 임베딩 생성을 위한 모델 클래스


## 예제 코드

실제 사용 예제는 다음 통합 테스트를 참조하세요:

- [ZhipuAiEmbeddingModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-zhipu-ai/src/test/java/dev/langchain4j/community/model/zhipu/ZhipuAiEmbeddingModelIT.java) - Zhipu AI 임베딩 모델 사용 예제
