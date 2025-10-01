---
sidebar_position: 26
---

# Weaviate

https://weaviate.io/

## Maven 의존성

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-weaviate</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

## API

- `WeaviateEmbeddingStore`

## 사용법

|      매개변수      | 설명                                                                                                                                                                                                      | 필수/선택               |
|:-------------------:|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------|
|      `apiKey`       | Weaviate API 키입니다. 로컬 배포에서는 필요하지 않습니다.                                                                                                                                                        | 선택                        |
|      `scheme`       | 클러스터 URL의 스킴(예: "https")입니다. Weaviate 클러스터의 세부 정보에서 확인할 수 있습니다.                                                                                                                         | 필수                        |
|       `host`        | 클러스터 URL의 호스트(예: "langchain4j-4jw7ufd9.weaviate.network")입니다. Weaviate 클러스터의 세부 정보에서 확인할 수 있습니다.                                                                                           | 필수                        |
|       `port`        | 포트(예: 8080)입니다.                                                                                                                                                                                             | 선택                        |
|    `objectClass`    | 저장할 객체 클래스(예: "MyGreatClass")입니다. 대문자로 시작해야 합니다.                                                                                                                    | 선택 (기본값: `Default`)   |
|     `avoidDups`     | `true` (기본값)인 경우, `WeaviateEmbeddingStore`가 제공된 텍스트 세그먼트를 기반으로 해시된 ID를 생성하여 DB에서 중복 항목을 방지합니다. false인 경우 무작위 ID가 생성됩니다.            | 선택 (기본값: `true`)      |
| `consistencyLevel`  | 일관성 레벨: `ONE`, `QUORUM` (기본값) 또는 `ALL`. 자세한 내용은 [여기](https://weaviate.io/developers/weaviate/concepts/replication-architecture/consistency#tunable-write-consistency)를 참조하세요.                | 선택 (기본값: `QUORUM`)    |
| `useGrpcForInserts` | 배치 삽입에만 HTTP 대신 GRPC를 사용합니다. 검색에는 여전히 HTTP 구성이 필요합니다.                                                                                                                      | 선택                        |
|    `securedGrpc`    | GRPC 연결이 보안됩니다.                                                                                                                                                                                  | 선택                        |
|     `grpcPort`      | 포트(예: 50051)입니다.                                                                                                                                                                                            | 선택                        |
|   `textFieldName`   | `TextSegment`의 텍스트를 포함하는 필드의 이름입니다.                                                                                                                                                 | 선택 (기본값: `text`)      |
| `metadataFieldName` | `Metadata` 항목이 저장되는 필드의 이름입니다. 빈 문자열(`""`)로 설정하면 `Metadata` 항목이 루트 객체에 저장됩니다. 루트 객체를 사용하는 경우 `metadataKeys` 사용을 권장합니다. | 선택 (기본값: `_metadata`) |
|   `metadataKeys`    | 영속화되어야 하는 메타데이터 키입니다.                                                                                                                                                                          | 선택                        |

## 예제

- [WeaviateEmbeddingStoreExample](https://github.com/langchain4j/langchain4j-examples/blob/main/weaviate-example/src/main/java/WeaviateEmbeddingStoreExample.java)
