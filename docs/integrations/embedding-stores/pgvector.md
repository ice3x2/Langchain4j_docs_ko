---
sidebar_position: 19
---

# PGVector

LangChain4j는 [PGVector](https://github.com/pgvector/pgvector)와 원활하게 통합되어 개발자가
PostgreSQL에 벡터 임베딩을 직접 저장하고 쿼리할 수 있게 합니다. 이 통합은 의미론적 검색,
RAG 등의 애플리케이션에 이상적입니다.

## Maven 의존성

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-pgvector</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## Gradle 의존성

```implementation 'dev.langchain4j:langchain4j-pgvector:1.6.0-beta12'```

## API

- `PgVectorEmbeddingStore`

## 매개변수 요약

| Plain Java 프로퍼티     | 설명                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 기본값   | 필수/선택                                                                                                                                                                                                                                                                 |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `datasource`            | 데이터베이스 연결에 사용되는 `DataSource` 객체입니다. 제공되지 않는 경우 `host`, `port`, `user`, `password`, `database`를 개별적으로 제공해야 합니다.                                                                                                                                                                                                                                                                                                      | 없음            | `host`, `port`, `user`, `password`, `database`가 개별적으로 제공되지 않은 경우 필수입니다.                                                                                                                                                                                     |
| `host`                  | PostgreSQL 서버의 호스트명입니다. `DataSource`가 제공되지 않은 경우 필수입니다.                                                                                                                                                                                                                                                                                                                                                                                   | 없음            | `DataSource`가 제공되지 않은 경우 필수                                                                                                                                                                                                                                          |
| `port`                  | PostgreSQL 서버의 포트 번호입니다. `DataSource`가 제공되지 않은 경우 필수입니다.                                                                                                                                                                                                                                                                                                                                                                                | 없음            | `DataSource`가 제공되지 않은 경우 필수                                                                                                                                                                                                                                          |
| `user`                  | 데이터베이스 인증을 위한 사용자명입니다. `DataSource`가 제공되지 않은 경우 필수입니다.                                                                                                                                                                                                                                                                                                                                                                                | 없음            | `DataSource`가 제공되지 않은 경우 필수                                                                                                                                                                                                                                          |
| `password`              | 데이터베이스 인증을 위한 비밀번호입니다. `DataSource`가 제공되지 않은 경우 필수입니다.                                                                                                                                                                                                                                                                                                                                                                                | 없음            | `DataSource`가 제공되지 않은 경우 필수                                                                                                                                                                                                                                          |
| `database`              | 연결할 데이터베이스의 이름입니다. `DataSource`가 제공되지 않은 경우 필수입니다.                                                                                                                                                                                                                                                                                                                                                                                  | 없음            | `DataSource`가 제공되지 않은 경우 필수                                                                                                                                                                                                                                          |
| `table`                 | 임베딩을 저장하는 데 사용되는 데이터베이스 테이블의 이름입니다.                                                                                                                                                                                                                                                                                                                                                                                                    | 없음            | 필수                                                                                                                                                                                                                                                                          |
| `dimension`             | 임베딩 벡터의 차원입니다. 사용 중인 임베딩 모델과 일치해야 합니다. 동적으로 설정하려면 `embeddingModel.dimension()`을 사용하세요.                                                                                                                                                                                                                                                                                                                                         | 없음            | 필수                                                                                                                                                                                                                                                                          |
| `useIndex`              | IVFFlat 인덱스는 벡터를 리스트로 나누고 쿼리 벡터에 가장 가까운 리스트의 하위 집합을 검색합니다. HNSW보다 빌드 시간이 빠르고 메모리를 적게 사용하지만 쿼리 성능(속도-재현율 트레이드오프 측면)은 낮습니다. [IVFFlat](https://github.com/pgvector/pgvector#ivfflat) 인덱스를 사용해야 합니다.                                                                                                                                    | `false`         | 선택                                                                                                                                                                                                                                                                          |
| `indexListSize`         | IVFFlat 인덱스의 리스트 개수입니다.                                                                                                                                                                                                                                                                                                                                                                                                                     | 없음            | 필수 시점: `useIndex`가 `true`인 경우, `indexListSize`를 반드시 제공해야 하며 0보다 커야 합니다. 그렇지 않으면 테이블 초기화 중에 프로그램이 예외를 발생시킵니다. 선택 시점: `useIndex`가 `false`인 경우, 이 프로퍼티는 무시되며 설정할 필요가 없습니다. |
| `createTable`           | 임베딩 테이블을 자동으로 생성할지 지정합니다.                                                                                                                                                                                                                                                                                                                                                                                                | `true`          | 선택                                                                                                                                                                                                                                                                          |
| `dropTableFirst`        | 테이블을 다시 생성하기 전에 삭제할지 지정합니다(테스트에 유용).                                                                                                                                                                                                                                                                                                                                                                                   | `false`         | 선택                                                                                                                                                                                                                                                                          |
| `metadataStorageConfig` | 임베딩과 관련된 메타데이터를 처리하기 위한 구성 객체입니다. 세 가지 저장 모드를 지원합니다: <ul><li>**COLUMN_PER_KEY**: 메타데이터 키를 미리 알고 있는 정적 메타데이터용.</li><li>**COMBINED_JSON**: 메타데이터 키를 미리 알 수 없는 동적 메타데이터용. JSON으로 데이터를 저장합니다. (기본값)</li><li>**COMBINED_JSONB**: JSON과 유사하지만 대규모 데이터셋에서 최적화된 쿼리를 위해 바이너리 형식으로 저장됩니다.</li></ul> | `COMBINED_JSON` | 선택. 설정하지 않으면 `COMBINED_JSON`과 함께 기본 구성이 사용됩니다.                                                                                                                                                                                                       |

## 예제

PGVector의 기능을 시연하기 위해 Docker화된 PostgreSQL 설정을 사용할 수 있습니다. Testcontainers를 활용하여
PGVector가 포함된 PostgreSQL을 실행합니다.

#### Docker로 빠른 시작

PGVector 확장이 포함된 PostgreSQL 인스턴스를 빠르게 설정하려면 다음 Docker 명령을 사용할 수 있습니다:

```
docker run --rm --name langchain4j-postgres-test-container -p 5432:5432 -e POSTGRES_USER=my_user -e POSTGRES_PASSWORD=my_password pgvector/pgvector
```

#### 명령 설명:

- ```docker run```: 새 컨테이너를 실행합니다.
- ```--rm```: 중지 후 컨테이너를 자동으로 제거하여 잔여 데이터가 남지 않도록 합니다.
- ```--name langchain4j-postgres-test-container```: 쉬운 식별을 위해 컨테이너 이름을 langchain4j-postgres-test-container로
  지정합니다.
- ```-p 5432:5432```: 로컬 머신의 포트 5432를 컨테이너의 포트 5432에 매핑합니다.
- ```-e POSTGRES_USER=my_user```: PostgreSQL 사용자명을 my_user로 설정합니다.
- ```-e POSTGRES_PASSWORD=my_password```: PostgreSQL 비밀번호를 my_password로 설정합니다.
- ```pgvector/pgvector```: PGVector 확장이 사전 구성된 Docker 이미지를 지정합니다.

다음은 PgVectorEmbeddingStore를 생성하는 방법을 보여주는 두 가지 코드 예제입니다. 첫 번째는 필수 매개변수만 사용하고,
두 번째는 사용 가능한 모든 매개변수를 구성합니다.

1. 필수 매개변수만 사용

```java
EmbeddingStore<TextSegment> embeddingStore = PgVectorEmbeddingStore.builder()
        .host("localhost")                           // 필수: PostgreSQL 인스턴스의 호스트
        .port(5432)                                  // 필수: PostgreSQL 인스턴스의 포트
        .database("postgres")                        // 필수: 데이터베이스 이름
        .user("my_user")                             // 필수: 데이터베이스 사용자
        .password("my_password")                     // 필수: 데이터베이스 비밀번호
        .table("my_embeddings")                      // 필수: 임베딩을 저장할 테이블 이름
        .dimension(embeddingModel.dimension())       // 필수: 임베딩의 차원
        .build();
```

2. 모든 매개변수 설정

이 변형에서는 DataSource, useIndex, indexListSize, createTable, dropTableFirst, metadataStorageConfig와 같은
일반적으로 사용되는 모든 선택적 매개변수를 포함합니다. 필요에 따라 이러한 값을 조정하세요:

 ```java
DataSource dataSource = ...;                 // 사전 구성된 DataSource(사용 가능한 경우)

EmbeddingStore<TextSegment> embeddingStore = PgVectorEmbeddingStore.builder()
        // 연결 및 테이블 매개변수
        .datasource(dataSource)                      // 선택: host/port 자격 증명 대신 DataSource를 사용하는 경우
        .host("localhost")
        .port(5432)
        .database("postgres")
        .user("my_user")
        .password("my_password")
        .table("my_embeddings")

        // 임베딩 차원
        .dimension(embeddingModel.dimension())      // 필수: 임베딩 모델의 출력 차원과 일치해야 함

        // 인덱싱 및 성능 옵션
        .useIndex(true)                             // IVFFlat 인덱스 활성화
        .indexListSize(100)                         // IVFFlat 인덱스의 리스트 개수

        // 테이블 생성 옵션
        .createTable(true)                          // 테이블이 존재하지 않으면 자동으로 생성
        .dropTableFirst(false)                      // 먼저 테이블을 삭제하지 않음 (새로 시작하려면 true로 설정)

        // 메타데이터 저장 형식
        .metadataStorageConfig(MetadataStorageConfig.combinedJsonb()) // 메타데이터를 결합된 JSONB 컬럼으로 저장

        .build();
```

빠르게 시작하기 위한 최소 구성만 원한다면 첫 번째 예제를 사용하세요.
두 번째 예제는 더 많은 제어와 사용자 정의를 위해 사용 가능한 모든 빌더 매개변수를 활용하는 방법을 보여줍니다.

- [예제](https://github.com/langchain4j/langchain4j-examples/tree/main/pgvector-example/src/main/java)
