---
sidebar_position: 19
---

# Cloudflare Workers AI

https://developers.cloudflare.com/workers-ai/

Cloudflare Workers AI는 엣지에서 실행되는 서버리스 AI 추론 플랫폼입니다. 다양한 오픈 소스 모델을 지원하며, 글로벌 네트워크에서 낮은 지연 시간으로 AI 모델을 실행할 수 있습니다.

## Maven 의존성

프로젝트에 다음 의존성을 추가하세요:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-workers-ai</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```


## API 클래스

Workers AI 통합에서 사용할 수 있는 주요 클래스:

- `WorkersAiChatModel` - 채팅 기반 대화형 모델
- `WorkersAiLanguageModel` - 텍스트 생성 언어 모델


## 예제 코드

실제 사용 예제는 다음 통합 테스트를 참조하세요:

- [WorkerAIChatModelIT](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-workers-ai/src/test/java/dev/langchain4j/model/workersai/WorkersAiChatModelIT.java) - 채팅 모델 사용 예제
- [WorkerAILanguageModelIT](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-workers-ai/src/test/java/dev/langchain4j/model/workersai/WorkersAiLanguageModelIT.java) - 언어 모델 사용 예제