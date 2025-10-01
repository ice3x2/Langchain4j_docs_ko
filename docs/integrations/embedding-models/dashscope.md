---
sidebar_position: 5
---

# DashScope

[DashScope](https://dashscope.aliyun.com/)은 [Alibaba Cloud](https://www.alibabacloud.com/)에서 개발한 플랫폼입니다.
프로덕션 환경에서 AI/ML 모델을 사용할 때 모델 시각화, 모니터링 및 디버깅을 위한 인터페이스를 제공합니다.
이 플랫폼을 통해 사용자는 성능 지표를 시각화하고, 모델 동작을 추적하며,
배포 주기 초기에 잠재적인 문제를 식별할 수 있습니다.

[Qwen](https://tongyi.aliyun.com/) 모델은 [Alibaba Cloud](https://www.alibabacloud.com/)에서 개발한
생성형 AI 모델 시리즈입니다. Qwen 모델 패밀리는 텍스트 생성, 요약, 질의응답 및 다양한 NLP 작업을 위해
특별히 설계되었습니다.

자세한 내용은 [DashScope 문서](https://help.aliyun.com/zh/model-studio/getting-started/?spm=a2c4g.11186623.help-menu-2400256.d_0.6655453aLIyxGp)를 참조하세요.
LangChain4j는 [DashScope Java SDK](https://help.aliyun.com/zh/dashscope/java-sdk-best-practices?spm=a2c4g.11186623.0.0.272a1507Ne69ja)를 사용하여
DashScope과 통합됩니다.

## Maven 의존성

:::note
`1.0.0-alpha1`부터 `langchain4j-dashscope`는 `langchain4j-community`로 마이그레이션되었고
`langchain4j-community-dashscope`로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-dashscope</artifactId>
    <version>${이전 버전}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-dashscope</artifactId>
    <version>${최신 버전}</version>
</dependency>
```

또는 BOM을 사용하여 의존성을 일관되게 관리할 수 있습니다:

```xml

<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${최신 버전}</version>
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```

## 구성 가능한 매개변수

`QwenEmbeddingModel`을 초기화할 때 다음 매개변수를 구성할 수 있습니다:

| 프로퍼티  | 설명                                                                  | 기본값                                                                           |
|-----------|------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| baseUrl   | 연결할 URL. HTTP 또는 websocket을 사용하여 DashScope에 연결할 수 있습니다 | https://dashscope.aliyuncs.com/api/v1/services/embeddings/text-embedding/text-embedding |
| apiKey    | API 키                                                                  |                                                                                         |
| modelName | 사용할 모델                                                            | text-embedding-v2                                                                       |

## 예제

- [QwenEmbeddingModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-dashscope/src/test/java/dev/langchain4j/community/model/dashscope/QwenEmbeddingModelIT.java)
