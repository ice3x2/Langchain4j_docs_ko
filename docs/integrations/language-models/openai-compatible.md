---
title: OpenAI 호환 언어 모델
sidebar_position: 17
---

# OpenAI 호환 언어 모델

많은 서비스와 도구들이 OpenAI 호환 API를 제공합니다. LangChain4j와 함께 사용하는 일반적인 접근 방법은 다음과 같습니다:

1. **기본 URL 식별:** 서비스의 API 엔드포인트를 찾습니다. 보통 `/v1`로 끝납니다.
2. **API 키 획득:** 서비스가 인증을 요구하는 경우 API 키를 받습니다. 서비스가 로컬이고 키가 필요하지 않은 경우 `apiKey` 매개변수로 플레이스홀더를 넣습니다.
3. **모델 이름 지정:** 서비스에 사용할 올바른 모델 이름을 결정합니다. 이는 종종 필수입니다.
4. **`OpenAiChatModel` 또는 `OpenAiStreamingChatModel` 구성:**

    ```java
    ChatModel model = OpenAiChatModel.builder()
            .baseUrl("YOUR_API_BASE_URL") // 예: "http://localhost:8000/v1"
            .apiKey("YOUR_API_KEY_OR_PLACEHOLDER") // 예: "sk-yourkey" 또는 "none"
            .modelName("MODEL_NAME_AS_PER_PROVIDER_DOCS") // 예: "gpt-3.5-turbo" 또는 사용자 정의 이름
            // 필요에 따라 temperature, timeout 등 다른 구성 추가
            .logRequests(true)
            .logResponses(true)
            .build();
    ```
아래에 Groq, Docker Model Runner, GPT4All, Ollama, LM Studio를 포함한 인기 있는 OpenAI 호환 API의 구체적인 예제를 제공합니다.

### 목차:
- [OpenAI 호환 언어 모델 사용을 위한 전제 조건](#openai-호환-언어-모델-사용을-위한-전제-조건)
- [Groq](#groq)
- [Docker Model Runner](#docker-model-runner)
- [GPT4All](#gpt4all)
- [Ollama](#ollama)
- [LM Studio](#lm-studio)

## OpenAI 호환 언어 모델 사용을 위한 전제 조건

LangChain4j의 OpenAI 모듈은 로컬 및 클라우드 기반 솔루션을 포함한 다양한 OpenAI 호환 API와 함께 사용할 수 있습니다. 아래의 각 모델에 대해 [표준 OpenAI 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/open-ai-examples/src/main/java/OpenAiChatModelExamples.java)처럼 모델과 채팅하는 데 사용할 수 있는 `ChatModel`을 생성하는 방법을 보여줍니다.

먼저 `pom.xml` 또는 Gradle 빌드 파일에 OpenAI 모듈이 있는지 확인하세요:

### 일반 Java
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai</artifactId>
    <version>1.6.0</version>
</dependency>
```

### Spring Boot
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-spring-boot-starter</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## Groq

### 개요
[Groq](https://groq.com)는 매우 빠른 추론 속도를 위해 LPU(Language Processing Unit)를 사용하여 최적화된 클라우드 기반 추론 플랫폼입니다. 최신 오픈 소스 언어 모델을 제공합니다.

### 설정

1. [Groq 개발자 포털](https://console.groq.com/keys)에서 API 키를 받습니다
2. 기본 URL을 `https://api.groq.com/openai/v1`으로 설정합니다
3. Groq가 지원하는 모델을 지정합니다 (예: `llama3-70b-8192`, `mixtral-8x7b-32768`)

### Java 예제
```java
ChatModel model = OpenAiChatModel.builder()
        .baseUrl("https://api.groq.com/openai/v1")
        .apiKey("여러분의-groq-api-키") // 실제 Groq API 키
        .modelName("llama3-70b-8192") // 또는 다른 지원 모델
        .temperature(0.7)
        .maxTokens(1000)
        .build();

String response = model.chat("인공 지능의 주요 이점은 무엇인가요?");
System.out.println(response);
```

## Docker Model Runner

### 개요
ModelZ의 [Docker Model Runner](https://github.com/tensorchord/modelz-llm)는 OpenAI 호환 API를 제공하는 Docker 컨테이너에서 언어 모델을 실행할 수 있게 해줍니다. 로컬 및 자체 호스팅 배포에 이상적입니다.

### 설정

1. Docker Model Runner를 시작합니다:
```bash
docker run -d -p 8000:8000 modelzai/llm-leaderboard:mistral-7b-instruct
```
2. 기본 URL을 `http://localhost:8000/v1`으로 설정합니다
3. API 키가 필요하지 않으므로 플레이스홀더를 사용합니다

### Java 예제
```java
ChatModel model = OpenAiChatModel.builder()
        .baseUrl("http://localhost:8000/v1")
        .apiKey("api-키-불필요") // Docker Model Runner는 인증이 필요하지 않음
        .modelName("gpt-3.5-turbo") // Docker Model Runner가 이 형식을 기대함
        .logRequests(true)
        .logResponses(true)
        .build();

String response = model.chat("Langchain4j란 무엇인가요?");
System.out.println(response);
```

## GPT4All

### 개요
[GPT4All](https://gpt4all.io)은 Mistral, Llama 등을 포함한 오픈 소스 언어 모델을 로컬에서 실행하기 위한 무료 사용 데스크톱 애플리케이션입니다. OpenAI 호환 API를 제공합니다.

### 설정

1. [GPT4All 다운로드 및 설치](https://gpt4all.io/index.html)
2. OpenAI 호환 서버를 활성화합니다:
   - 설정 → API 서버로 이동
   - "API 서버 활성화" 체크
   - 기본적으로 `http://localhost:4891`에서 실행됩니다
3. 설치된 모델을 하나 이상 다운로드합니다 (예: Mistral Instruct)

### Java 예제
```java
ChatModel model = OpenAiChatModel.builder()
        .baseUrl("http://localhost:4891/v1")
        .apiKey("gpt4all") // GPT4All은 특별한 API 키가 필요하지 않음
        .modelName("mistral-7b-instruct-v0.1.Q4_0") // GPT4All에서 정확한 모델 이름 사용
        .temperature(0.7)
        .build();

String response = model.chat("한국 역사에서 중요한 사건을 설명해주세요.");
System.out.println(response);
```

## Ollama

### 개요
[Ollama](https://ollama.com)는 로컬에서 언어 모델을 실행하는 간단한 방법입니다. 실험적인 OpenAI 호환 API를 제공합니다.

### 설정

1. [Ollama 설치](https://ollama.com)
2. 모델을 풀다운합니다:
```bash
ollama pull llama2
```
3. Ollama는 기본적으로 `http://localhost:11434`에서 실행됩니다

### Java 예제
```java
ChatModel model = OpenAiChatModel.builder()
        .baseUrl("http://localhost:11434/v1")
        .apiKey("ollama") // Ollama는 API 키가 필요하지 않음
        .modelName("llama2") // Ollama에서 풀한 모델 이름 사용
        .temperature(0.7)
        .build();

String response = model.chat("기계 학습과 딥러닝의 차이점을 설명해주세요.");
System.out.println(response);
```

:::note
Ollama는 실험적인 OpenAI 호환성을 가지고 있습니다. 더 나은 통합을 위해 [네이티브 Ollama 통합](/integrations/language-models/ollama)을 사용하는 것을 고려하세요.
:::

## LM Studio

### 개요
[LM Studio](https://lmstudio.ai)는 로컬 언어 모델을 실행하기 위한 사용자 친화적인 데스크톱 애플리케이션으로 OpenAI 호환 서버를 포함합니다.

### 설정

1. [LM Studio 다운로드](https://lmstudio.ai)
2. UI를 통해 모델 다운로드
3. 로컬 서버 시작:
   - 서버 탭으로 이동
   - 모델 선택
   - "서버 시작" 클릭
   - 기본적으로 `http://localhost:1234`에서 실행됩니다

### Java 예제
```java
ChatModel model = OpenAiChatModel.builder()
        .baseUrl("http://localhost:1234/v1")
        .apiKey("lm-studio") // LM Studio는 API 키가 필요하지 않음
        .modelName("모델-파일-이름") // LM Studio에서 로드된 모델 이름
        .temperature(0.7)
        .maxTokens(500)
        .build();

String response = model.chat("태양계의 행성들을 나열해주세요.");
System.out.println(response);
```

## 문제 해결

### 일반적인 문제

1. **연결 거부됨:** 서비스가 실행 중이고 올바른 포트에서 수신 대기 중인지 확인하세요.
2. **모델을 찾을 수 없음:** 공급자 문서에 지정된 정확한 모델 이름을 사용하세요.
3. **인증 실패:** 일부 서비스는 API 키가 필요하고 다른 서비스는 플레이스홀더를 허용합니다.

### 디버깅 팁

실제로 전송되고 수신되는 내용을 보려면 로깅을 활성화하세요:
```java
.logRequests(true)
.logResponses(true)
```

이는 API 호환성 문제나 잘못된 구성을 식별하는 데 도움이 됩니다.