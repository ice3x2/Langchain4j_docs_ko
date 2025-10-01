---
sidebar_position: 1
---

# 인프로세스 (ONNX)

LangChain4j는 동일한 Java 프로세스에서 실행되는 [ONNX 런타임](https://onnxruntime.ai/docs/get-started/with-java.html) 기반의 로컬 스코어링 (리랭킹) 모델을 제공합니다.

ONNX 형식이라면 많은 모델(예: [Hugging Face](https://huggingface.co/)의 모델)을 사용할 수 있습니다.

모델을 ONNX 형식으로 변환하는 방법에 대한 정보는 [여기](https://huggingface.co/docs/optimum/exporters/onnx/usage_guides/export_a_model)에서 확인할 수 있습니다.

ONNX 형식으로 이미 변환된 많은 모델들은 [여기](https://huggingface.co/Xenova)에서 사용할 수 있습니다.

### 사용법

기본적으로 스코어링 (리랭킹) 모델은 CPU를 사용합니다.
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-onnx-scoring</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```
```java
String pathToModel = "/home/langchain4j/model.onnx";
String pathToTokenizer = "/home/langchain4j/tokenizer.json";
OnnxScoringModel scoringModel = new OnnxScoringModel(pathToModel, pathToTokenizer);

Response<Double> response = scoringModel.score("쿼리", "패시지");
Double score = response.content();
```

GPU를 사용하려면 `onnxruntime_gpu` 버전을 [여기](https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html)에서 찾을 수 있습니다.
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-onnx-scoring</artifactId>
    <version>1.6.0-beta12</version>
    <exclusions>
        <exclusion>
            <groupId>com.microsoft.onnxruntime</groupId>
            <artifactId>onnxruntime</artifactId>
        </exclusion>
    </exclusions>
</dependency>

<!-- 1.18.0은 CUDA 12.x를 지원합니다 -->
<dependency>
    <groupId>com.microsoft.onnxruntime</groupId>
    <artifactId>onnxruntime_gpu</artifactId>
    <version>1.18.0</version>
</dependency>
```

```java
String pathToModel = "/home/langchain4j/model.onnx";
String pathToTokenizer = "/home/langchain4j/tokenizer.json";

OrtSession.SessionOptions options = new OrtSession.SessionOptions();
options.addCUDA(0);
OnnxScoringModel scoringModel = new OnnxScoringModel(pathToModel, options, pathToTokenizer);

Response<Double> response = scoringModel.score("쿼리", "패시지");
Double score = response.content();
```