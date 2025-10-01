---
sidebar_position: 3
---

# Jina

- [Jina Reranker 문서](https://jina.ai/reranker)
- [Jina Reranker API](https://api.jina.ai/redoc#tag/rerank)


### 소개

리랭커는 검색의 초기 결과 세트(종종 임베딩/토큰 기반 검색에서 제공됨)를 가져와 사용자의 의도와 더 밀접하게 일치하도록 재평가하는 고급 AI 모델입니다.
단순한 용어 일치를 넘어 검색 쿼리와 문서 내용 간의 더 깊은 상호작용을 고려합니다.


### Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-jina</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

### 사용법

```java


ScoringModel scoringModel = JinaScoringModel.builder()
    .apiKey(System.getenv("JINA_API_KEY"))
    .modelName("jina-reranker-v2-base-multilingual")
    .build();

ContentAggregator contentAggregator = ReRankingContentAggregator.builder()
    .scoringModel(scoringModel)
    ...
    .build();

RetrievalAugmentor retrievalAugmentor = DefaultRetrievalAugmentor.builder()
    ...
    .contentAggregator(contentAggregator)
    .build();

return AiServices.builder(Assistant.class)
    .chatModel(...)
    .retrievalAugmentor(retrievalAugmentor)
    .build();
```