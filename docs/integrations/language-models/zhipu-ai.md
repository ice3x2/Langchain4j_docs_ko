---
sidebar_position: 20
---

# ZhiPu AI

[ZhiPu AI](https://www.zhipuai.cn/)는 텍스트 생성, 텍스트 임베딩, 이미지 생성 등을 포함한 모델 서비스를 제공하는 플랫폼입니다. 자세한 내용은 [ZhiPu AI 오픈 플랫폼](https://open.bigmodel.cn/)을 참조할 수 있습니다.
LangChain4j는 [HTTP 엔드포인트](https://bigmodel.cn/dev/api/normal-model/glm-4)를 사용하여 ZhiPu AI와 통합됩니다. 우리는 HTTP 엔드포인트에서 공식 SDK로 마이그레이션하는 것을 고려하고 있으며 모든 도움을 환영합니다!

## Maven 의존성

일반 Java 또는 Spring Boot 애플리케이션에서 ZhiPu AI를 LangChain4j와 함께 사용할 수 있습니다.

### 일반 Java

:::note
`1.0.0-alpha1`부터 `langchain4j-zhipu-ai`는 `langchain4j-community`로 마이그레이션되었으며
`langchain4j-community-zhipu-ai`로 이름이 변경되었습니다
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-zhipu-ai</artifactId>
    <version>${이전 버전}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-zhipu-ai</artifactId>
    <version>${최신 버전}</version>
</dependency>
```

또는 BOM을 사용하여 일관된 의존성 관리를 할 수 있습니다:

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

### Spring Boot

:::note
`1.0.0-alpha1`부터 `langchain4j-zhipu-ai-spring-boot-starter`는 `langchain4j-community`로 마이그레이션되었으며
`langchain4j-community-zhipu-ai-spring-boot-starter`로 이름이 변경되었습니다
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-zhipu-ai-spring-boot-starter</artifactId>
    <version>${이전 버전}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-zhipu-ai-spring-boot-starter</artifactId>
    <version>${최신 버전}</version>
</dependency>
```

또는 BOM을 사용하여 일관된 의존성 관리를 할 수 있습니다:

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

`langchain4j-community-zhipu-ai`는 사용할 수 있는 7가지 모델을 제공합니다:

- `ZhipuAiChatModel`
- `ZhipuAiStreamingChatModel`
- `ZhipuAiLanguageModel`
- `ZhipuAiStreamingLanguageModel`
- `ZhipuAiEmbeddingModel`
- `ZhipuAiImageModel`
- `ZhipuAiScoringModel`

`ZhipuAiChatModel`을 초기화할 때 다음 매개변수를 구성할 수 있습니다:

| 프로퍼티             | 설명                                                                                                  | 기본값                               |
|-----------------|-----------------------------------------------------------------------------------------------------|-------------------------------------|
| baseUrl         | ZhipuAI API의 기본 URL, 설정되지 않으면 공식 기본 URL 사용.                                         | https://open.bigmodel.cn/api/paas/v4/ |
| apiKey          | ZhipuAI의 API 키.                                                                                     |                                     |
| maxRetries      | 재시도 최대 횟수.                                                                                      | 3                                   |
| model           | 사용할 모델                                                                                            | glm-4                               |
| temperature     | 샘플링 온도로 값 범위는 [0.0, 1.0]                                                                     |                                     |
| topP            | topP 샘플링 방법에서 취한 확률 누적 값.                                                                |                                     |
| maxToken        | 출력 토큰의 최대 개수.                                                                                 |                                     |
| requestId       | 요청에서 반환된 요청 ID.                                                                               |                                     |
| doSample        | 샘플링 전략을 사용할지 여부. 값이 `true`면 온도 값과 topP 값이 사용됩니다.                             | true                                |
| stop            | 모델이 텍스트를 중지하는 중지 단어.                                                                    |                                     |
| tools           | 비스트리밍 채팅의 도구. 사용자는 여러 도구를 입력할 수 있습니다.                                       |                                     |
| toolChoice      | 도구 선택 옵션. 값은 `auto` 또는 도구 유형입니다.                                                      |                                     |
| userId          | 최종 사용자를 위한 고유 식별자로, 남용 모니터링 및 감지에 도움이 됩니다.                              |                                     |
| webSearchEnable | 웹 검색 기능 스위치, 활성화하면 질문과 맥락에 따라 실시간 정보를 검색합니다. 기본값은 `false`입니다.    | false                               |

## 예제

- [ZhipuAiChatModelIT](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-zhipu-ai/src/test/java/dev/langchain4j/community/model/zhipuai/ZhipuAiChatModelIT.java)