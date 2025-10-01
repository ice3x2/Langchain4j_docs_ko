---
sidebar_position: 4
---

# Google Cloud Vertex AI 랭킹 API

- [Google Cloud Vertex AI 랭킹 문서](https://cloud.google.com/generative-ai-app-builder/docs/ranking)
- [Google Cloud Vertex AI 랭킹 API 설명](https://cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1/projects.locations.rankingConfigs/rank)


### 소개

Google Cloud Vertex AI 랭킹 API는 주어진 쿼리에 대한 검색된 문서의 관련성을 정제하여 검색 결과를 향상시키는 강력한 도구입니다.
전통적인 검색 방법과 달리, 고급 머신 러닝 알고리즘을 활용하여 쿼리와 문서 모두의 의미론적 맥락을 이해하고
더 정확하고 관련성 있는 결과를 제공합니다. API는 쿼리와 각 문서 간의 의미론적 관계를 분석하여
계산된 관련성 점수를 기반으로 후보 문서를 재정렬할 수 있어, 가장 관련성 있는 결과가
검색 결과 페이지 상단에 나타나도록 보장합니다.

### Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-vertex-ai</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

### 사용법

모델을 구성하려면 다음을 지정해야 합니다:
* Google Cloud 프로젝트 ID,
* 프로젝트 번호,
* 위치 (예: `us-central1`, `europe-west1`),
* 사용하려는 모델.

> 참고: 프로젝트 번호는 Google Cloud 콘솔에서 찾거나 `gcloud projects describe your-project-id`를 실행하여 찾을 수 있습니다.

`score(text, query)` 및 `score(segment, query)` 메서드를 통해
단일 문자열 또는 `TextSegment`를 쿼리에 대해 점수를 매길 수 있습니다.

`scoreAll(segments, query)` 메서드를 사용하여 쿼리에 대해
여러 문자열 또는 `TextSegment`들의 점수를 매기는 것도 가능합니다:

```java
VertexAiScoringModel scoringModel = VertexAiScoringModel.builder()
    .projectId(System.getenv("GCP_PROJECT_ID"))
    .projectNumber(System.getenv("GCP_PROJECT_NUM"))
    .projectLocation(System.getenv("GCP_LOCATION"))
    .model("semantic-ranker-512")
    .build();

Response<List<Double>> score = scoringModel.scoreAll(Stream.of(
        "하늘은 레일리 산란이라는 현상으로 인해 파란색으로 보입니다. " +
            "햇빛은 무지개의 모든 색으로 구성됩니다. 파란 빛은 다른 색보다 " +
            "파장이 짧아서 더 쉽게 산란됩니다.",

        "낮 동안 펼쳐진 캔버스,\n" +
            "햇빛이 춤추고 놀기를 배우는 곳.\n" +
            "파란색, 산란된 빛의 색조,\n" +
            "부드럽고 밝은 부드러운 속삭임."
        ).map(TextSegment::from).collect(Collectors.toList()),
    "하늘은 왜 파란색인가요?");

// [0.8199999928474426, 0.4300000071525574]
```

특정 `title` 키가 있는 `TextSegment`를 전달하면, 랭커 모델은 계산에서 이 메타데이터를 고려할 수 있습니다.
사용자 정의 제목 키를 지정하려면 `titleMetadataKey()` 빌더 메서드를 사용할 수 있습니다.

`AiServices`와 `contentAgregator()` 메서드를 사용하여 스코어링 모델을 사용할 수 있으며,
이는 스코어링 모델을 지정할 수 있는 `ContentAggregator` 클래스를 받습니다:

```java
VertexAiScoringModel scoringModel = VertexAiScoringModel.builder()
    .projectId(System.getenv("GCP_PROJECT_ID"))
    .projectNumber(System.getenv("GCP_PROJECT_NUM"))
    .projectLocation(System.getenv("GCP_LOCATION"))
    .model("semantic-ranker-512")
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