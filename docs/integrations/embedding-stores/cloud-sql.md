# Google Cloud SQL for PostgreSQL

[Cloud SQL](https://cloud.google.com/sql/docs/postgres)은 고성능, 원활한 통합 및 인상적인 확장성을 제공하는 완전 관리형 관계형 데이터베이스 서비스입니다. Cloud SQL은 PostgreSQL과 100% 호환됩니다. Cloud SQL의 LangChain4j 통합을 활용하여 데이터베이스 애플리케이션을 확장하고 AI 기반 경험을 구축하세요.

이 모듈은 Cloud SQL for PostgreSQL 데이터베이스가 지원하는 `EmbeddingStore`를 구현합니다.

## 시작하기 전에

이 라이브러리를 사용하려면 먼저 다음 단계를 수행해야 합니다:

1. [클라우드 플랫폼 프로젝트를 선택하거나 생성합니다.](https://console.cloud.google.com/project)
2. [프로젝트에 대한 결제를 활성화합니다.](https://cloud.google.com/billing/docs/how-to/modify-project#enable_billing_for_a_project)
3. [CloudSQL API를 활성화합니다.](https://console.cloud.google.com/flows/enableapi?apiid=sql.googleapis.com)
4. [인증을 설정합니다.](https://googleapis.dev/python/google-api-core/latest/auth.html)

### Maven 의존성

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artificatId>langchain4j-community-cloud-sql-pg</artificatId>
    <version>${latest version here}</version>
</dependency>
```

## PostgresEmbeddingStore 사용법

벡터 스토어를 사용하여 텍스트 임베딩 데이터를 저장하고 벡터 검색을 수행합니다. `PostgresEmbeddingStore` 인스턴스는 제공된 `Builder`를 구성하여 생성할 수 있으며, 다음이 필요합니다:

- `PostgresEngine` 인스턴스
- 테이블 이름
- 스키마 이름 (선택사항, 기본값: "public")
- 콘텐츠 컬럼 (선택사항, 기본값: "content")
- 임베딩 컬럼 (선택사항, 기본값: "embedding")
- ID 컬럼 (선택사항, 기본값: "langchain_id")
- 메타데이터 컬럼 이름들 (선택사항)
- 추가 메타데이터 JSON 컬럼 (선택사항, 기본값: "langchain_metadata")
- 무시할 메타데이터 컬럼 이름들 (선택사항)
- 거리 전략 (선택사항, 기본값: DistanceStrategy.COSINE_DISTANCE)
- 쿼리 옵션 (선택사항)

사용 예제:
```java
import dev.langchain4j.data.document.Metadata;
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.onnx.allminilml6v2.AllMiniLmL6V2EmbeddingModel;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.EmbeddingMatch;
import dev.langchain4j.store.embedding.EmbeddingSearchRequest;
import dev.langchain4j.store.embedding.EmbeddingSearchResult;
import dev.langchain4j.engine.EmbeddingStoreConfig;
import dev.langchain4j.engine.PostgresEngine;
import dev.langchain4j.engine.MetadataColumn;
import dev.langchain4j.store.embedding.cloudsql.PostgresEmbeddingStore;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import java.util.stream.Collectors;

PostgresEngine engine = new PostgresEngine.Builder()
    .projectId("")
    .region("")
    .instance("")
    .database("")
    .build();

PostgresEmbeddingStore store = new PostgresEmbeddingStore.Builder(engine, TABLE_NAME)
    .build();

List<String> testTexts = Arrays.asList("cat", "dog", "car", "truck");
List<Embedding> embeddings = new ArrayList<>();
List<TextSegment> textSegments = new ArrayList<>();
EmbeddingModel embeddingModel = new AllMiniLmL6V2EmbeddingModel();

for (String text : testTexts) {
    Map<String, Object> metaMap = new HashMap<>();
    metaMap.put("my_metadata", "string");
    Metadata metadata = new Metadata(metaMap);
    textSegments.add(new TextSegment(text, metadata));
    embeddings.add(MyEmbeddingModel.embed(text).content());
}
List<String> ids = store.addAll(embeddings, textSegments);
// "cat" 검색
EmbeddingSearchRequest request = EmbeddingSearchRequest.builder()
        .queryEmbedding(embeddings.get(0))
        .maxResults(10)
        .minScore(0.9)
        .build();
List<EmbeddingMatch<TextSegment>> result = store.search(request).matches();
// "cat" 삭제
store.removeAll(singletonList(result.get(0).embeddingId()));
```
