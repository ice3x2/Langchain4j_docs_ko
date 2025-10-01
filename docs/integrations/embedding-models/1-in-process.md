---
sidebar_position: 1
---

# 인프로세스 (ONNX)

LangChain4j는 maven 의존성으로 패키징된 인기 있는 로컬 임베딩 모델을 제공합니다.
이들은 [ONNX 런타임](https://onnxruntime.ai/docs/get-started/with-java.html)으로 구동되며
동일한 Java 프로세스에서 실행됩니다.

각 모델은 2가지 버전으로 제공됩니다: 원본과 양자화 버전(maven artifact 이름에 `-q` 접미사, 클래스 이름에 `Quantized`가 포함됨).

예제:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-embeddings-all-minilm-l6-v2</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```
```java
EmbeddingModel embeddingModel = new AllMiniLmL6V2EmbeddingModel();
Response<Embedding> response = embeddingModel.embed("test");
Embedding embedding = response.content();
```

또는 양자화 버전:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-embeddings-all-minilm-l6-v2-q</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```
```java
EmbeddingModel embeddingModel = new AllMiniLmL6V2QuantizedEmbeddingModel();
Response<Embedding> response = embeddingModel.embed("test");
Embedding embedding = response.content();
```

전체 임베딩 모델 목록은 [여기](https://github.com/langchain4j/langchain4j-embeddings)에서 확인할 수 있습니다.


## 병렬 처리

기본적으로 임베딩 프로세스는 사용 가능한 모든 CPU 코어를 사용하여 병렬화되므로,
각 `TextSegment`는 별도의 스레드에서 임베딩됩니다.

병렬화는 `Executor`를 사용하여 수행됩니다.
기본적으로 인프로세스 임베딩 모델은 사용 가능한 프로세서 수와 동일한 수의 스레드를 가진
캐시된 스레드 풀을 사용합니다.
스레드는 1초 동안 캐시됩니다.

모델을 생성할 때 사용자 정의 `Executor` 인스턴스를 제공할 수 있습니다:
```java
Executor = ...;
EmbeddingModel embeddingModel = new AllMiniLmL6V2QuantizedEmbeddingModel(executor);
```

GPU를 사용한 임베딩은 아직 지원되지 않습니다.

## 커스텀 모델

ONNX 형식이라면 많은 모델(예: [Hugging Face](https://huggingface.co/)의 모델)을 사용할 수 있습니다.

모델을 ONNX 형식으로 변환하는 방법에 대한 정보는 [여기](https://huggingface.co/docs/optimum/exporters/onnx/usage_guides/export_a_model)에서 찾을 수 있습니다.

이미 ONNX 형식으로 변환된 많은 모델이 [여기](https://huggingface.co/Xenova)에서 제공됩니다.

커스텀 임베딩 모델 사용 예제:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-embeddings</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```
```java
String pathToModel = "/home/langchain4j/model.onnx";
String pathToTokenizer = "/home/langchain4j/tokenizer.json";
PoolingMode poolingMode = PoolingMode.MEAN;
EmbeddingModel embeddingModel = new OnnxEmbeddingModel(pathToModel, pathToTokenizer, poolingMode);

Response<Embedding> response = embeddingModel.embed("test");
Embedding embedding = response.content();
```

## 예제

- [InProcessEmbeddingModelExamples](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/embedding/model/InProcessEmbeddingModelExamples.java)
