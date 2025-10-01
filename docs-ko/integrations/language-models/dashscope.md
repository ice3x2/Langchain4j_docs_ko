---
sidebar_position: 5
---

# DashScope (Qwen)

[DashScope](https://dashscope.aliyun.com/)는 [Alibaba Cloud](https://www.alibabacloud.com/)에서 개발한 플랫폼입니다.
특히 프로덕션 환경에서 AI/ML 모델을 사용할 때 모델 시각화, 모니터링 및 디버깅을 위한 인터페이스를 제공합니다.
이 플랫폼을 통해 사용자는 성능 메트릭을 시각화하고, 모델 동작을 추적하며,
배포 주기 초기에 잠재적인 문제를 식별할 수 있습니다.

[Qwen](https://tongyi.aliyun.com/) 모델은 [Alibaba Cloud](https://www.alibabacloud.com/)에서 개발한 일련의 생성형 AI 모델입니다.
Qwen 모델 제품군은 텍스트 생성, 요약, 질문 응답 및 다양한 NLP 작업을 위해 특별히 설계되었습니다.

자세한 내용은 [DashScope 문서](https://help.aliyun.com/zh/model-studio/getting-started/?spm=a2c4g.11186623.help-menu-2400256.d_0.6655453aLIyxGp)를 참조할 수 있습니다.
LangChain4j는 [DashScope Java SDK](https://help.aliyun.com/zh/dashscope/java-sdk-best-practices?spm=a2c4g.11186623.0.0.272a1507Ne69ja)를 사용하여 DashScope와 통합됩니다.

## Maven 의존성

일반 Java 또는 Spring Boot 애플리케이션에서 DashScope를 LangChain4j와 함께 사용할 수 있습니다.

### 일반 Java

:::note
`1.0.0-alpha1`부터 `langchain4j-dashscope`는 `langchain4j-community`로 마이그레이션되었으며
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

### Spring Boot

:::note
`1.0.0-alpha1`부터 `langchain4j-dashscope-spring-boot-starter`는 `langchain4j-community`로 마이그레이션되었으며
`langchain4j-community-dashscope-spring-boot-starter`로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-dashscope-spring-boot-starter</artifactId>
    <version>${이전 버전}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-dashscope-spring-boot-starter</artifactId>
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

`langchain4j-community-dashscope`는 사용할 수 있는 4가지 모델을 제공합니다:

- `QwenChatModel`
- `QwenStreamingChatModel`
- `QwenLanguageModel`
- `QwenStreamingLanguageModel`

`langchain4j-dashscope`는 텍스트 생성 이미지 모델을 제공합니다:
- `WanxImageModel`

### `QwenChatModel`

`QwenChatModel`을 초기화할 때 다음 매개변수를 구성할 수 있습니다:

| 프로퍼티          | 설명                                                                                                                                                                                                                                                                  | 기본값                                                                                                                                                                                            |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| baseUrl           | 연결할 URL. HTTP 또는 웹소켓을 사용하여 DashScope에 연결할 수 있습니다                                                                                                                                                                                                 | [텍스트 추론](https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation) 및 [멀티모달](https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation) |
| apiKey            | API 키                                                                                                                                                                                                                                                                  |                                                                                                                                                                                                          |
| modelName         | 사용할 모델                                                                                                                                                                                                                                            | qwen-plus                                                                                                                                                                                                |
| topP              | 커널 샘플링을 위한 확률 임계값으로 모델이 생성하는 텍스트의 다양성을 제어합니다. `top_p`가 높을수록 생성된 텍스트가 더 다양해지고, 그 반대도 마찬가지입니다. 값 범위: (0, 1.0]. 일반적으로 이것이나 temperature 중 하나를 조정하되 둘 다 조정하지는 않는 것이 좋습니다. |                                                                                                                                                                                                          |
| topK              | 생성 과정에서 샘플링된 후보 집합의 크기                                                                                                                                                                                         |                                                                                                                                                                                                          |
| enableSearch      | 모델이 텍스트를 생성할 때 인터넷 검색 결과를 참조로 사용하는지 여부                                                                                                                                                                                    |                                                                                                                                                                                                          |
| seed              | seed 매개변수를 설정하면 텍스트 생성 과정이 더 결정적이 되며, 일반적으로 결과를 일관되게 만들기 위해 사용됩니다.                                                                                                                                   |                                                                                                                                                                                                          |
| repetitionPenalty | 모델 생성 중 연속 시퀀스의 반복. `repetition_penalty`를 증가시키면 모델 생성의 반복이 줄어들며, 1.0은 페널티가 없음을 의미합니다. 값 범위: (0, +inf)                                                                                        |                                                                                                                                                                                                          |
| temperature       | 모델이 생성하는 텍스트의 다양성을 제어하는 샘플링 온도. temperature가 높을수록 생성된 텍스트가 더 다양해지고, 그 반대도 마찬가지입니다. 값 범위: [0, 2)                                                                                    |                                                                                                                                                                                                          |
| stops             | stop 매개변수를 사용하면 모델이 지정된 문자열이나 token_id를 포함하려고 할 때 자동으로 텍스트 생성을 중지합니다.                                                                                                                                     |                                                                                                                                                                                                          |
| maxTokens         | 이 요청에서 반환되는 최대 토큰 수                                                                                                                                                                                                       |                                                                                                                                                                                                          |
| listeners         | 요청, 응답 및 오류를 리스닝하는 리스너                                                                                                                                                                                                      |                                                                                                                                                                                                          |

### `QwenStreamingChatModel`

`QwenChatModel`과 동일

### `QwenLanguageModel`

`listeners`를 제외하고 `QwenChatModel`과 동일

### `QwenStreamingLanguageModel`

`listeners`를 제외하고 `QwenChatModel`과 동일

## 예제

### 일반 Java

다음 코드를 사용하여 `QwenChatModel`을 초기화할 수 있습니다:

```java
ChatModel qwenModel = QwenChatModel.builder()
                    .apiKey("여기에 API 키 입력")
                    .modelName("qwen-max")
                    .build();
```

또는 다른 매개변수를 더 사용자 정의할 수 있습니다:

```java
ChatModel qwenModel = QwenChatModel.builder()
                    .apiKey("여기에 API 키 입력")
                    .modelName("qwen-max")
                    .enableSearch(true)
                    .temperature(0.7)
                    .maxTokens(4096)
                    .stops(List.of("Hello"))
                    .build();
```


텍스트로 이미지를 생성하는 방법:

```java
WanxImageModel wanxImageModel = WanxImageModel.builder()
                    .modelName("wanx2.1-t2i-plus")
                    .apiKey("Alibaba Cloud Bailian API 키")
                    .build();
Response<Image> response = wanxImageModel.generate("아름다운 여성");
System.out.println(response.content().url());

```

### Spring Boot

`langchain4j-community-dashscope-spring-boot-starter` 의존성을 도입한 후, 아래 구성을 사용하여 `QwenChatModel` 빈을 간단히 등록할 수 있습니다:

```properties
langchain4j.community.dashscope.chat-model.api-key=<여기에 API 키 입력>
langchain4j.community.dashscope.chat-model.model-name=qwen-max
# 프로퍼티는 `QwenChatModel`과 동일합니다
# 예:
# langchain4j.community.dashscope.chat-model.temperature=0.7
# langchain4j.community.dashscope.chat-model.max-tokens=4096
```

### 추가 예제

더 자세한 내용은 [LangChain4j Community](https://github.com/langchain4j/langchain4j-community/blob/main/models/langchain4j-community-dashscope/src/test/java/dev/langchain4j/community/model/dashscope)에서 확인할 수 있습니다.