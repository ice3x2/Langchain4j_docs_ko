---
sidebar_position: 8
---

# RAG (검색 증강 생성)

LLM의 지식은 학습된 데이터에 한정되어 있습니다.
LLM이 도메인별 지식이나 독점 데이터를 인식하도록 하려면 다음 방법을 사용할 수 있습니다:
- 이 섹션에서 다룰 RAG 사용
- 데이터로 LLM 파인튜닝
- [RAG와 파인튜닝 모두 결합](https://gorilla.cs.berkeley.edu/blogs/9_raft.html)


## RAG란 무엇인가?
간단히 말해, RAG는 데이터에서 관련 정보 조각을 찾아서
LLM에 전송하기 전에 프롬프트에 주입하는 방법입니다.
이렇게 하면 LLM이 (잘하면) 관련 정보를 얻게 되고 이 정보를 사용하여 답변할 수 있게 되어
환각 현상의 가능성을 줄일 수 있습니다.

관련 정보 조각은 다양한
[정보 검색](https://en.wikipedia.org/wiki/Information_retrieval) 방법을 사용하여 찾을 수 있습니다.
가장 인기 있는 방법은 다음과 같습니다:
- 전문(키워드) 검색. 이 방법은 TF-IDF와 BM25 같은 기법을 사용하여
쿼리(예: 사용자가 묻는 내용)의 키워드를
문서 데이터베이스와 매칭하여 문서를 검색합니다.
각 문서에서 이러한 키워드의 빈도와 관련성을 기반으로 결과의 순위를 매깁니다.
- 벡터 검색, "의미론적 검색"이라고도 알려짐.
텍스트 문서는 임베딩 모델을 사용하여 숫자 벡터로 변환됩니다.
그런 다음 쿼리 벡터와 문서 벡터 간의 코사인 유사도
또는 기타 유사도/거리 측정을 기반으로 문서를 찾고 순위를 매겨
더 깊은 의미론적 의미를 포착합니다.
- 하이브리드. 여러 검색 방법(예: 전문 + 벡터)을 결합하면 일반적으로 검색의 효과성이 향상됩니다.

현재 이 페이지는 주로 벡터 검색에 중점을 둡니다.
전문 및 하이브리드 검색은 현재 Azure AI Search 통합에서만 지원됩니다.
자세한 내용은 `AzureAiSearchContentRetriever`를 참조하세요.
가까운 미래에 전문 및 하이브리드 검색을 포함하도록 RAG 도구 상자를 확장할 계획입니다.


## RAG 단계
RAG 프로세스는 인덱싱과 검색의 2가지 별개의 단계로 나뉩니다.
LangChain4j는 두 단계 모두에 대한 도구를 제공합니다.

### 인덱싱

인덱싱 단계에서는 검색 단계에서 효율적인 검색이 가능하도록 문서가 사전 처리됩니다.

이 프로세스는 사용되는 정보 검색 방법에 따라 달라질 수 있습니다.
벡터 검색의 경우, 일반적으로 문서를 정리하고 추가 데이터 및 메타데이터로 보강하며,
더 작은 세그먼트로 분할(일명 청킹)하고, 이러한 세그먼트를 임베딩한 다음, 마지막으로 임베딩 스토어(일명 벡터 데이터베이스)에 저장하는 과정을 포함합니다.

인덱싱 단계는 일반적으로 오프라인으로 수행되므로 최종 사용자가 완료를 기다릴 필요가 없습니다.
예를 들어, 주말에 주 1회 내부 회사 문서를 재인덱싱하는 크론 작업을 통해 이를 달성할 수 있습니다.
인덱싱을 담당하는 코드는 인덱싱 작업만 처리하는 별도의 애플리케이션일 수도 있습니다.

그러나 일부 시나리오에서는 최종 사용자가 LLM에서 액세스할 수 있도록 자신의 사용자 정의 문서를 업로드하고 싶어할 수 있습니다.
이 경우 인덱싱은 온라인으로 수행되어야 하며 기본 애플리케이션의 일부여야 합니다.

다음은 인덱싱 단계의 단순화된 다이어그램입니다:
![](/img/rag-ingestion.png)


### 검색

검색 단계는 일반적으로 사용자가 인덱싱된 문서를 사용하여 답변해야 하는 질문을 제출할 때 온라인으로 수행됩니다.

이 프로세스는 사용되는 정보 검색 방법에 따라 달라질 수 있습니다.
벡터 검색의 경우, 일반적으로 사용자의 쿼리(질문)를 임베딩하고
임베딩 스토어에서 유사도 검색을 수행하는 작업이 포함됩니다.
관련 세그먼트(원본 문서의 조각)가 프롬프트에 주입되어 LLM으로 전송됩니다.

다음은 검색 단계의 단순화된 다이어그램입니다:
![](/img/rag-retrieval.png)


## LangChain4j의 RAG 종류

LangChain4j는 세 가지 종류의 RAG를 제공합니다:
- [Easy RAG](/tutorials/rag/#easy-rag): RAG를 시작하는 가장 쉬운 방법
- [Naive RAG](/tutorials/rag/#naive-rag): 벡터 검색을 사용한 RAG의 기본 구현
- [Advanced RAG](/tutorials/rag/#advanced-rag): 쿼리 변환, 여러 소스에서의 검색, 리랭킹 같은 추가 단계를 허용하는 모듈식 RAG 프레임워크


## Easy RAG
LangChain4j는 RAG를 가능한 한 쉽게 시작할 수 있도록 하는 "Easy RAG" 기능을 가지고 있습니다.
임베딩에 대해 배우거나, 벡터 스토어를 선택하거나, 올바른 임베딩 모델을 찾거나,
문서를 파싱하고 분할하는 방법을 알아낼 필요가 없습니다.
문서를 가리키기만 하면 LangChain4j가 마법을 부릴 것입니다.

사용자 정의 가능한 RAG가 필요한 경우 [다음 섹션](/tutorials/rag#core-rag-apis)으로 건너뛰세요.

Quarkus를 사용하는 경우 Easy RAG를 수행하는 더욱 쉬운 방법이 있습니다.
[Quarkus 문서](https://docs.quarkiverse.io/quarkus-langchain4j/dev/easy-rag.html)를 읽어보세요.

:::note
이러한 "Easy RAG"의 품질은 물론 맞춤형 RAG 설정보다 낮을 것입니다.
그러나 이것은 RAG에 대해 학습을 시작하거나 개념 증명을 만드는 가장 쉬운 방법입니다.
나중에 Easy RAG에서 더 고급 RAG로 원활하게 전환할 수 있으며,
점점 더 많은 측면을 조정하고 사용자 정의할 수 있습니다.
:::

1. `langchain4j-easy-rag` 의존성을 가져오기:
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-easy-rag</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```

2. 문서를 로드해 봅시다:
```java
List<Document> documents = FileSystemDocumentLoader.loadDocuments("/home/langchain4j/documentation");
```
이것은 지정된 디렉토리의 모든 파일을 로드합니다.

<details>
<summary>내부적으로 무슨 일이 일어나고 있나요?</summary>

다양한 문서 유형을 지원하는 Apache Tika 라이브러리가
문서 유형을 감지하고 파싱하는 데 사용됩니다.
사용할 `DocumentParser`를 명시적으로 지정하지 않았으므로,
`FileSystemDocumentLoader`는 SPI를 통해 `langchain4j-easy-rag` 의존성에서 제공하는
`ApacheTikaDocumentParser`를 로드합니다.
</details>

<details>
<summary>문서 로딩을 사용자 정의하는 방법은?</summary>

모든 하위 디렉토리에서 문서를 로드하려면 `loadDocumentsRecursively` 메서드를 사용할 수 있습니다:
```java
List<Document> documents = FileSystemDocumentLoader.loadDocumentsRecursively("/home/langchain4j/documentation");
```
추가로 glob 또는 정규식을 사용하여 문서를 필터링할 수 있습니다:
```java
PathMatcher pathMatcher = FileSystems.getDefault().getPathMatcher("glob:*.pdf");
List<Document> documents = FileSystemDocumentLoader.loadDocuments("/home/langchain4j/documentation", pathMatcher);
```

:::note
`loadDocumentsRecursively` 메서드를 사용할 때는 glob에서 단일 별표 대신
이중 별표를 사용하는 것이 좋습니다: `glob:**.pdf`.
:::
</details>

3. 이제 문서를 사전 처리하고 벡터 데이터베이스라고도 알려진 특수 임베딩 스토어에 저장해야 합니다.
이것은 사용자가 질문할 때 관련 정보 조각을 빠르게 찾기 위해 필요합니다.
15개 이상의 [지원되는 임베딩 스토어](/integrations/embedding-stores) 중 하나를 사용할 수 있지만,
간단함을 위해 인메모리 스토어를 사용합니다:
```java
InMemoryEmbeddingStore<TextSegment> embeddingStore = new InMemoryEmbeddingStore<>();
EmbeddingStoreIngestor.ingest(documents, embeddingStore);
```

<details>
<summary>내부적으로 무슨 일이 일어나고 있나요?</summary>

1. `EmbeddingStoreIngestor`는 SPI를 통해 `langchain4j-easy-rag` 의존성에서 `DocumentSplitter`를 로드합니다.
각 `Document`는 최대 300개의 토큰으로 구성되고
30개 토큰의 중첩을 가진 더 작은 조각(`TextSegment`들)으로 분할됩니다.

2. `EmbeddingStoreIngestor`는 SPI를 통해 `langchain4j-easy-rag` 의존성에서 `EmbeddingModel`을 로드합니다.
각 `TextSegment`는 `EmbeddingModel`을 사용하여 `Embedding`으로 변환됩니다.

:::note
우리는 Easy RAG의 기본 임베딩 모델로 [bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5)를 선택했습니다.
이 모델은 [MTEB 리더보드](https://huggingface.co/spaces/mteb/leaderboard)에서 인상적인 점수를 달성했으며,
양자화된 버전은 단지 24메가바이트의 공간만 차지합니다.
따라서 [ONNX Runtime](https://onnxruntime.ai/)을 사용하여 메모리에 쉽게 로드하고 동일한 프로세스에서 실행할 수 있습니다.

네, 맞습니다. 외부 서비스 없이 완전히 오프라인으로,
동일한 JVM 프로세스에서 텍스트를 임베딩으로 변환할 수 있습니다.
LangChain4j는 5개의 인기 있는 임베딩 모델을
[기본 제공](https://github.com/langchain4j/langchain4j-embeddings)합니다.
:::

3. 모든 `TextSegment`-`Embedding` 쌍이 `EmbeddingStore`에 저장됩니다.
</details>

4. 마지막 단계는 LLM에 대한 API 역할을 할 [AI Service](/tutorials/ai-services)를 생성하는 것입니다:
```java
interface Assistant {

    String chat(String userMessage);
}

ChatModel chatModel = OpenAiChatModel.builder()
    .apiKey(System.getenv("OPENAI_API_KEY"))
    .modelName(GPT_4_O_MINI)
    .build();

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(chatModel)
    .chatMemory(MessageWindowChatMemory.withMaxMessages(10))
    .contentRetriever(EmbeddingStoreContentRetriever.from(embeddingStore))
    .build();
```
여기서 우리는 `Assistant`가 OpenAI LLM을 사용하여 사용자 질문에 답변하고,
대화에서 최신 10개 메시지를 기억하며,
우리 문서를 포함하는 `EmbeddingStore`에서 관련 콘텐츠를 검색하도록 구성합니다.

5. 이제 대화할 준비가 되었습니다!
```java
String answer = assistant.chat("LangChain4j로 Easy RAG를 수행하는 방법은?");
```


## 핵심 RAG API
LangChain4j는 단순한 것부터 고급까지 다양한 사용자 정의 RAG 파이프라인을 쉽게 구축할 수 있도록
풍부한 API 세트를 제공합니다.
이 섹션에서는 주요 도메인 클래스와 API를 다룹니다.


### Document
`Document` 클래스는 단일 PDF 파일이나 웹 페이지와 같은 전체 문서를 나타냅니다.
현재 `Document`는 텍스트 정보만 나타낼 수 있지만,
향후 업데이트에서는 이미지와 표도 지원할 수 있게 될 예정입니다.

<details>
<summary>유용한 메서드</summary>

- `Document.text()`: `Document`의 텍스트를 반환합니다
- `Document.metadata()`: `Document`의 `Metadata`를 반환합니다 (아래 "Metadata" 섹션 참조)
- `Document.toTextSegment()`: `Document`를 `TextSegment`로 변환합니다 (아래 "TextSegment" 섹션 참조)
- `Document.from(String, Metadata)`: 텍스트와 `Metadata`로부터 `Document`를 생성합니다
- `Document.from(String)`: 빈 `Metadata`를 가진 텍스트로부터 `Document`를 생성합니다
</details>

### Metadata
각 `Document`는 `Metadata`를 포함합니다.
이것은 `Document`에 대한 메타 정보를 저장하며, 이름, 출처, 최종 업데이트 날짜, 소유자
또는 기타 관련 세부 정보를 포함합니다.

`Metadata`는 키가 `String` 타입이고
값이 다음 타입 중 하나인 키-값 맵으로 저장됩니다: `String`, `Integer`, `Long`, `Float`, `Double`, `UUID`.

`Metadata`는 여러 이유로 유용합니다:
- LLM에 대한 프롬프트에 `Document`의 콘텐츠를 포함시킬 때,
메타데이터 항목도 포함될 수 있어 LLM에게 고려할 추가 정보를 제공합니다.
예를 들어, `Document` 이름과 출처를 제공하면 LLM의 콘텐츠 이해를 향상시킬 수 있습니다.
- 프롬프트에 포함할 관련 콘텐츠를 검색할 때,
`Metadata` 항목으로 필터링할 수 있습니다.
예를 들어, 의미론적 검색을 특정 소유자에게 속한 `Document`만으로
좁힐 수 있습니다.
- `Document`의 출처가 업데이트될 때(예: 문서의 특정 페이지),
메타데이터 항목(예: "id", "source" 등)으로 해당 `Document`를 쉽게 찾아
동기화를 유지하기 위해 `EmbeddingStore`에서도 업데이트할 수 있습니다.

<details>
<summary>유용한 메서드</summary>

- `Metadata.from(Map)`: `Map`으로부터 `Metadata`를 생성합니다
- `Metadata.put(String key, String value)` / `put(String, int)` / 등: `Metadata`에 항목을 추가합니다
- `Metadata.putAll(Map)`: `Metadata`에 여러 항목을 추가합니다
- `Metadata.getString(String key)` / `getInteger(String key)` / 등: `Metadata` 항목의 값을 반환하고 필요한 타입으로 캐스팅합니다
- `Metadata.containsKey(String key)`: `Metadata`가 지정된 키의 항목을 포함하는지 확인합니다
- `Metadata.remove(String key)`: 키로 `Metadata`에서 항목을 제거합니다
- `Metadata.copy()`: `Metadata`의 복사본을 반환합니다
- `Metadata.toMap()`: `Metadata`를 `Map`으로 변환합니다
- `Metadata.merge(Metadata)`: 현재 `Metadata`를 다른 `Metadata`와 병합합니다
</details>

### Document Loader
`String`으로부터 `Document`를 생성할 수 있지만, 라이브러리에 포함된 문서 로더 중 하나를 사용하는 것이 더 간단한 방법입니다:
- `langchain4j` 모듈의 `FileSystemDocumentLoader`
- `langchain4j` 모듈의 `ClassPathDocumentLoader`
- `langchain4j` 모듈의 `UrlDocumentLoader`
- `langchain4j-document-loader-amazon-s3` 모듈의 `AmazonS3DocumentLoader`
- `langchain4j-document-loader-azure-storage-blob` 모듈의 `AzureBlobStorageDocumentLoader`
- `langchain4j-document-loader-github` 모듈의 `GitHubDocumentLoader`
- `langchain4j-document-loader-google-cloud-storage` 모듈의 `GoogleCloudStorageDocumentLoader`
- `langchain4j-document-loader-selenium` 모듈의 `SeleniumDocumentLoader`
- `langchain4j-document-loader-playwright` 모듈의 `PlaywrightDocumentLoader`
- `langchain4j-document-loader-tencent-cos` 모듈의 `TencentCosDocumentLoader`


### Document Parser
`Document`는 PDF, DOC, TXT 등 다양한 형식의 파일을 나타낼 수 있습니다.
이러한 각 형식을 파싱하기 위해 라이브러리에 포함된 여러 구현체를 가진 `DocumentParser` 인터페이스가 있습니다:
- `langchain4j` 모듈의 `TextDocumentParser`: 일반 텍스트 형식의 파일을 파싱할 수 있습니다 (예: TXT, HTML, MD 등)
- `langchain4j-document-parser-apache-pdfbox` 모듈의 `ApachePdfBoxDocumentParser`: PDF 파일을 파싱할 수 있습니다
- `langchain4j-document-parser-apache-poi` 모듈의 `ApachePoiDocumentParser`: MS Office 파일 형식을 파싱할 수 있습니다
(예: DOC, DOCX, PPT, PPTX, XLS, XLSX 등)
- `langchain4j-document-parser-apache-tika` 모듈의 `ApacheTikaDocumentParser`:
거의 모든 기존 파일 형식을 자동으로 감지하고 파싱할 수 있습니다

다음은 파일 시스템에서 하나 또는 여러 `Document`를 로드하는 방법의 예시입니다:
```java
// 단일 문서 로드
Document document = FileSystemDocumentLoader.loadDocument("/home/langchain4j/file.txt", new TextDocumentParser());

// 디렉토리에서 모든 문서 로드
List<Document> documents = FileSystemDocumentLoader.loadDocuments("/home/langchain4j", new TextDocumentParser());

// 디렉토리에서 모든 *.txt 문서 로드
PathMatcher pathMatcher = FileSystems.getDefault().getPathMatcher("glob:*.txt");
List<Document> documents = FileSystemDocumentLoader.loadDocuments("/home/langchain4j", pathMatcher, new TextDocumentParser());

// 디렉토리와 그 하위 디렉토리에서 모든 문서 로드
List<Document> documents = FileSystemDocumentLoader.loadDocumentsRecursively("/home/langchain4j", new TextDocumentParser());
```

`DocumentParser`를 명시적으로 지정하지 않고도 문서를 로드할 수 있습니다.
이 경우 기본 `DocumentParser`가 사용됩니다.
기본 파서는 SPI를 통해 로드됩니다 (예: `langchain4j-document-parser-apache-tika` 또는 `langchain4j-easy-rag`가 가져와진 경우).
SPI를 통해 `DocumentParser`가 발견되지 않으면 `TextDocumentParser`가 폴백으로 사용됩니다.


### Document Transformer
`DocumentTransformer` 구현체는 다음과 같은 다양한 문서 변환을 수행할 수 있습니다:
- 정리: `Document`의 텍스트에서 불필요한 노이즈를 제거하여 토큰을 절약하고 산만함을 줄일 수 있습니다.
- 필터링: 검색에서 특정 `Document`를 완전히 제외합니다.
- 보강: 잠재적으로 검색 결과를 향상시키기 위해 `Document`에 추가 정보를 추가할 수 있습니다.
- 요약: `Document`를 요약할 수 있으며, 짧은 요약을 `Metadata`에 저장하여
나중에 각 `TextSegment`(아래에서 다룰 예정)에 포함시켜 잠재적으로 검색을 개선할 수 있습니다.
- 기타.

이 단계에서 `Metadata` 항목을 추가, 수정 또는 제거할 수도 있습니다.

현재 기본 제공되는 유일한 구현체는 `langchain4j-document-transformer-jsoup` 모듈의
`HtmlToTextDocumentTransformer`이며,
이는 원시 HTML에서 원하는 텍스트 콘텐츠와 메타데이터 항목을 추출할 수 있습니다.

만능 솔루션은 없으므로, 고유한 데이터에 맞춘
자체 `DocumentTransformer`를 구현하는 것을 권장합니다.


### Graph Transformer

`GraphTransformer`는 노드와 관계 같은 **의미론적 그래프 요소**를 추출하여 비구조화된 `Document` 객체를 구조화된 `GraphDocument`로 변환하는 인터페이스입니다.
원시 텍스트를 구조화된 의미론적 그래프로 변환하는 데 이상적입니다.

`GraphTransformer`는 원시 문서를 `GraphDocument`로 변환합니다. 여기에는 다음이 포함됩니다:

* 텍스트의 엔티티나 개념을 나타내는 **노드** (`GraphNode`) 세트.
* 해당 엔티티가 어떻게 연결되는지를 나타내는 **관계** (`GraphEdge`) 세트.
* `source`로서의 원본 `Document`.

기본 구현체는 `LLMGraphTransformer`이며, 프롬프트 엔지니어링을 사용하여 자연어에서 그래프 정보를 추출하기 위해 언어 모델(예: OpenAI)을 사용합니다.

#### 주요 이점

* **엔티티 및 관계 추출**: 핵심 개념과 의미론적 연결을 식별합니다.
* **그래프 표현**: 출력은 지식 그래프 또는 그래프 데이터베이스에 통합할 준비가 되어 있습니다.
* **모델 기반 파싱**: 대규모 언어 모델을 사용하여 비구조화된 텍스트에서 구조를 추론합니다.

#### Maven 의존성

```xml
<dependency>
  <groupId>dev.langchain4j</groupId>
  <artifactId>langchain4j-community-llm-graph-transformer</artifactId>
  <version>${latest version here}</version>
</dependency>
```

#### 사용 예시

```java
import dev.langchain4j.data.document.Document;
import dev.langchain4j.model.openai.OpenAiChatModel;
import dev.langchain4j.community.data.document.graph.GraphDocument;
import dev.langchain4j.community.data.document.graph.GraphNode;
import dev.langchain4j.community.data.document.graph.GraphEdge;
import dev.langchain4j.community.data.document.transformer.graph.GraphTransformer;
import dev.langchain4j.community.data.document.transformer.graph.llm.LLMGraphTransformer;

import java.time.Duration;
import java.util.Set;

public class GraphTransformerExample {
    public static void main(String[] args) {
        // LLM으로 지원되는 GraphTransformer 생성
        GraphTransformer transformer = new LLMGraphTransformer(
            OpenAiChatModel.builder()
                .apiKey(System.getenv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .build()
        );

        // 입력 문서
        Document document = Document.from("Barack Obama was born in Hawaii and served as the 44th President of the United States.");

        // 문서 변환
        GraphDocument graphDocument = transformer.transform(document);

        // 노드와 관계에 접근
        Set<GraphNode> nodes = graphDocument.nodes();
        Set<GraphEdge> relationships = graphDocument.relationships();

        nodes.forEach(System.out::println);
        relationships.forEach(System.out::println);
    }
}
```

#### 출력 예시

```
GraphNode(name=Barack Obama, type=Person)
GraphNode(name=Hawaii, type=Location)
GraphEdge(from=Barack Obama, predicate=was born in, to=Hawaii)

GraphEdge(from=Barack Obama, predicate=served as, to=President of the United States)
```



### Text Segment
`Document`가 로드되면, 더 작은 세그먼트(조각)로 분할(청킹)할 차례입니다.
LangChain4j의 도메인 모델은 `Document`의 세그먼트를 나타내는 `TextSegment` 클래스를 포함합니다.
이름에서 알 수 있듯이 `TextSegment`는 텍스트 정보만 나타낼 수 있습니다.

<details>
<summary>분할할까요, 말까요?</summary>

전체 지식 기반 대신 관련된 몇 개의 세그먼트만
프롬프트에 포함하려는 몇 가지 이유가 있습니다:
- LLM은 제한된 컨텍스트 윈도우를 가지고 있어 전체 지식 기반이 맞지 않을 수 있습니다
- 프롬프트에 더 많은 정보를 제공할수록 LLM이 처리하고 응답하는 데 더 오래 걸립니다
- 프롬프트에 더 많은 정보를 제공할수록 더 많은 비용을 지불합니다
- 프롬프트의 관련 없는 정보는 LLM을 산만하게 하고 환각의 가능성을 높일 수 있습니다
- 프롬프트에 더 많은 정보를 제공할수록 LLM이 어떤 정보를 기반으로 응답했는지 설명하기 어렵습니다

지식 기반을 더 작고 소화하기 쉬운 세그먼트로 분할하여 이러한 문제를 해결할 수 있습니다.
그 세그먼트는 얼마나 커야 할까요? 좋은 질문입니다. 항상 그렇듯이, 상황에 따라 다릅니다.

현재 널리 사용되는 2가지 접근 방식이 있습니다:
1. 각 문서(예: PDF 파일, 웹 페이지 등)는 원자적이고 분할할 수 없습니다.
RAG 파이프라인의 검색 중에 가장 관련성 높은 N개의 문서가 검색되어 프롬프트에 주입됩니다.
문서가 상당히 길 수 있으므로 이 경우 긴 컨텍스트 LLM을 사용해야 할 가능성이 높습니다.
이 접근 방식은 일부 세부 사항을 놓칠 수 없는 경우와 같이
완전한 문서를 검색하는 것이 중요한 경우에 적합합니다.
- 장점: 컨텍스트가 손실되지 않습니다.
- 단점:
  - 더 많은 토큰이 소비됩니다.
  - 때로는 문서에 여러 섹션/주제가 포함될 수 있으며, 모든 것이 쿼리와 관련이 있는 것은 아닙니다.
  - 다양한 크기의 전체 문서가 단일 고정 길이 벡터로 압축되기 때문에 벡터 검색 품질이 저하됩니다.

2. 문서는 챕터, 단락 또는 때로는 문장과 같은 더 작은 세그먼트로 분할됩니다.
RAG 파이프라인의 검색 중에 가장 관련성 높은 N개의 세그먼트가 검색되어 프롬프트에 주입됩니다.
각 세그먼트가 LLM이 이해할 수 있는 충분한 컨텍스트/정보를 제공하도록 보장하는 것이 과제입니다.
컨텍스트가 누락되면 LLM이 주어진 세그먼트를 잘못 해석하고 환각을 일으킬 수 있습니다.
일반적인 전략은 문서를 중첩이 있는 세그먼트로 분할하는 것이지만, 이것이 문제를 완전히 해결하지는 못합니다.
여기서 도움이 될 수 있는 몇 가지 고급 기술이 있습니다. 예를 들어, "문장 윈도우 검색", "자동 병합 검색",
"상위 문서 검색" 등이 있습니다.
여기서는 자세히 들어가지 않겠지만, 본질적으로 이러한 방법은 검색된 세그먼트 주변의 더 많은 컨텍스트를 가져오는 데 도움이 되어
LLM에게 검색된 세그먼트 앞뒤의 추가 정보를 제공합니다.
- 장점:
  - 벡터 검색의 더 나은 품질.
  - 토큰 소비 감소.
- 단점: 일부 컨텍스트가 여전히 손실될 수 있습니다.

</details>

<details>
<summary>유용한 메서드</summary>

- `TextSegment.text()`: `TextSegment`의 텍스트를 반환합니다
- `TextSegment.metadata()`: `TextSegment`의 `Metadata`를 반환합니다
- `TextSegment.from(String, Metadata)`: 텍스트와 `Metadata`로부터 `TextSegment`를 생성합니다
- `TextSegment.from(String)`: 빈 `Metadata`를 가진 텍스트로부터 `TextSegment`를 생성합니다
</details>

### Document Splitter
LangChain4j는 여러 기본 제공 구현체를 가진 `DocumentSplitter` 인터페이스를 가지고 있습니다:
- `DocumentByParagraphSplitter`
- `DocumentByLineSplitter`
- `DocumentBySentenceSplitter`
- `DocumentByWordSplitter`
- `DocumentByCharacterSplitter`
- `DocumentByRegexSplitter`
- 재귀적: `DocumentSplitters.recursive(...)`

모두 다음과 같이 작동합니다:
1. 원하는 `TextSegment`의 크기와 선택적으로
문자 또는 토큰 단위의 중첩을 지정하여 `DocumentSplitter`를 인스턴스화합니다.
2. `DocumentSplitter`의 `split(Document)` 또는 `splitAll(List<Document>)` 메서드를 호출합니다.
3. `DocumentSplitter`는 주어진 `Document`를 더 작은 단위로 분할하며,
그 성질은 스플리터에 따라 다릅니다. 예를 들어, `DocumentByParagraphSplitter`는
문서를 단락으로 나누고 (2개 이상의 연속된 개행 문자로 정의됨),
`DocumentBySentenceSplitter`는 OpenNLP 라이브러리의 문장 감지기를 사용하여
문서를 문장으로 분할합니다.
4. `DocumentSplitter`는 이러한 더 작은 단위(단락, 문장, 단어 등)를 `TextSegment`로 결합하며,
단계 1에서 설정한 제한을 초과하지 않는 선에서 단일 `TextSegment`에 가능한 많은 단위를 포함하려고 시도합니다.
일부 단위가 여전히 `TextSegment`에 맞지 않을 정도로 크면 하위 스플리터를 호출합니다.
이것은 맞지 않는 단위를 더 세분화된 단위로 분할할 수 있는 또 다른 `DocumentSplitter`입니다.
모든 `Metadata` 항목은 `Document`에서 각 `TextSegment`로 복사됩니다.
각 텍스트 세그먼트에 고유한 메타데이터 항목 "index"가 추가됩니다.
첫 번째 `TextSegment`는 `index=0`을 포함하고, 두 번째는 `index=1`을 포함하는 식입니다.


### Text Segment Transformer
`TextSegmentTransformer`는 위에서 설명한 `DocumentTransformer`와 비슷하지만 `TextSegment`를 변환합니다.

`DocumentTransformer`와 마찬가지로 만능 솔루션은 없으므로,
고유한 데이터에 맞춤화된 자체 `TextSegmentTransformer`를 구현하는 것을 권장합니다.

검색을 개선하는 데 상당히 잘 작동하는 한 가지 기법은
각 `TextSegment`에 `Document` 제목이나 짧은 요약을 포함시키는 것입니다.


### Embedding
`Embedding` 클래스는 임베드된 콘텐츠(일반적으로 `TextSegment`와 같은 텍스트)의
"의미론적 의미"를 나타내는 숫자 벡터를 캐픍슐화합니다.

벡터 임베딩에 대해 더 자세히 알아보기:
- https://www.elastic.co/what-is/vector-embedding
- https://www.pinecone.io/learn/vector-embeddings/
- https://cloud.google.com/blog/topics/developers-practitioners/meet-ais-multitool-vector-embeddings

<details>
<summary>유용한 메서드</summary>

- `Embedding.dimension()`: 임베딩 벡터의 차원(그 길이)을 반환합니다
- `CosineSimilarity.between(Embedding, Embedding)`: 2개의 `Embedding` 간의 코사인 유사도를 계산합니다
- `Embedding.normalize()`: 임베딩 벡터를 정규화합니다 (제자리에서)
</details>


### Embedding Model
`EmbeddingModel` 인터페이스는 텍스트를 `Embedding`으로 변환하는 특별한 유형의 모델을 나타냅니다.

현재 지원되는 임베딩 모델은 [여기](/category/embedding-models)에서 찾을 수 있습니다.

<details>
<summary>유용한 메서드</summary>

- `EmbeddingModel.embed(String)`: 주어진 텍스트를 임베드합니다
- `EmbeddingModel.embed(TextSegment)`: 주어진 `TextSegment`를 임베드합니다
- `EmbeddingModel.embedAll(List<TextSegment>)`: 주어진 모든 `TextSegment`를 임베드합니다
- `EmbeddingModel.dimension()`: 이 모델이 생성하는 `Embedding`의 차원을 반환합니다
</details>


### Embedding Store
`EmbeddingStore` 인터페이스는 벡터 데이터베이스라고도 알려진 `Embedding`의 저장소를 나타냅니다.
이것은 유사한(임베딩 공간에서 가까운) `Embedding`의 저장과 효율적인 검색을 허용합니다.

현재 지원되는 임베딩 스토어는 [여기](/integrations/embedding-stores)에서 찾을 수 있습니다.

`EmbeddingStore`는 `Embedding`을 단독으로 또는 해당 `TextSegment`와 함께 저장할 수 있습니다:
- ID로 `Embedding`만 저장할 수 있습니다. 원본 임베드된 데이터는 다른 곳에 저장하고 ID를 사용하여 연결할 수 있습니다.
- `Embedding`과 임베드된 원본 데이터(일반적으로 `TextSegment`) 모두를 저장할 수 있습니다.

<details>
<summary>유용한 메서드</summary>

- `EmbeddingStore.add(Embedding)`: 주어진 `Embedding`을 스토어에 추가하고 랜덤 ID를 반환합니다
- `EmbeddingStore.add(String id, Embedding)`: 지정된 ID를 가진 주어진 `Embedding`을 스토어에 추가합니다
- `EmbeddingStore.add(Embedding, TextSegment)`: 연결된 `TextSegment`를 가진 주어진 `Embedding`을 스토어에 추가하고 랜덤 ID를 반환합니다
- `EmbeddingStore.addAll(List<Embedding>)`: 주어진 `Embedding` 리스트를 스토어에 추가하고 랜덤 ID 리스트를 반환합니다
- `EmbeddingStore.addAll(List<Embedding>, List<TextSegment>)`: 연결된 `TextSegment`를 가진 주어진 `Embedding` 리스트를 스토어에 추가하고 랜덤 ID 리스트를 반환합니다
- `EmbeddingStore.addAll(List<String> ids, List<Embedding>, List<TextSegment>)`: 연결된 ID와 `TextSegment`를 가진 주어진 `Embedding` 리스트를 스토어에 추가합니다
- `EmbeddingStore.search(EmbeddingSearchRequest)`: 가장 유사한 `Embedding`을 검색합니다
- `EmbeddingStore.remove(String id)`: ID로 스토어에서 단일 `Embedding`을 제거합니다
- `EmbeddingStore.removeAll(Collection<String> ids)`: 주어진 컨렉션에 ID가 있는 스토어의 모든 `Embedding`을 제거합니다.
- `EmbeddingStore.removeAll(Filter)`: 지정된 `Filter`와 일치하는 모든 `Embedding`을 스토어에서 제거합니다
- `EmbeddingStore.removeAll()`: 스토어에서 모든 `Embedding`을 제거합니다
</details>


####  EmbeddingSearchRequest
`EmbeddingSearchRequest`는 `EmbeddingStore`에서 검색할 요청을 나타냅니다.
다음 속성을 가지고 있습니다:
- `Embedding queryEmbedding`: 참조로 사용되는 임베딩.
- `int maxResults`: 반환할 최대 결과 수. 선택적 매개변수입니다. 기본값: 3.
- `double minScore`: 0부터 1까지(포함)의 최소 점수. 점수가 `minScore` 이상인 임베딩만 반환됩니다. 선택적 매개변수입니다. 기본값: 0.
- `Filter filter`: 검색 중에 `Metadata`에 적용할 필터. `Metadata`가 `Filter`와 일치하는 `TextSegment`만 반환됩니다.

#### Filter
`Filter`는 벡터 검색을 수행할 때 `Metadata` 항목으로 필터링할 수 있게 합니다.

현재 다음 `Filter` 타입/연산이 지원됩니다:
-  `IsEqualTo`
-  `IsNotEqualTo`
-  `IsGreaterThan`
-  `IsGreaterThanOrEqualTo`
-  `IsLessThan`
-  `IsLessThanOrEqualTo`
-  `IsIn`
-  `IsNotIn`
-  `ContainsString`
-  `And`
-  `Not`
-  `Or`

:::note
모든 임베딩 스토어가 `Metadata`로 필터링을 지원하는 것은 아니므로,
[여기](https://docs.langchain4j.dev/integrations/embedding-stores/)에서 "Filtering by Metadata" 열을 참조하세요.

`Metadata`로 필터링을 지원하는 일부 스토어는 모든 가능한 `Filter` 타입/연산을 지원하지 않습니다.
예를 들어, `ContainsString`은 현재 Milvus, PgVector, Qdrant에서만 지원됩니다.
:::

`Filter`에 대한 자세한 내용은 [여기](https://github.com/langchain4j/langchain4j/pull/610)에서 찾을 수 있습니다.


#### EmbeddingSearchResult
`EmbeddingSearchResult`는 `EmbeddingStore`에서의 검색 결과를 나타냅니다.
`EmbeddingMatch` 리스트를 포함합니다.


#### Embedding Match
`EmbeddingMatch`는 관련성 점수, ID, 원본 임베드된 데이터(일반적으로 `TextSegment`)와 함께 매치된 `Embedding`을 나타냅니다.


### Embedding Store Ingestor
`EmbeddingStoreIngestor`는 수집 파이프라인을 나타내며
`Document`를 `EmbeddingStore`에 수집하는 역할을 담당합니다.

가장 간단한 구성에서 `EmbeddingStoreIngestor`는 제공된 `Document`를
지정된 `EmbeddingModel`을 사용하여 임베드하고, `Embedding`과 함께 지정된 `EmbeddingStore`에 저장합니다:

```java
EmbeddingStoreIngestor ingestor = EmbeddingStoreIngestor.builder()
        .embeddingModel(embeddingModel)
        .embeddingStore(embeddingStore)
        .build();

ingestor.ingest(document1);
ingestor.ingest(document2, document3);
IngestionResult ingestionResult = ingestor.ingest(List.of(document4, document5, document6));
```

`EmbeddingStoreIngestor`의 모든 `ingest()` 메서드는 `IngestionResult`를 반환합니다.
`IngestionResult`는 임베딩에 사용된 토큰 수를 보여주는 `TokenUsage`를 포함한
유용한 정보를 포함합니다.

선택적으로, `EmbeddingStoreIngestor`는 지정된 `DocumentTransformer`를 사용하여 `Document`를 변환할 수 있습니다.
이것은 임베딩하기 전에 `Document`를 정리, 보강 또는 포맷하려는 경우 유용합니다.

선택적으로, `EmbeddingStoreIngestor`는 지정된 `DocumentSplitter`를 사용하여 `Document`를 `TextSegment`로 분할할 수 있습니다.
이것은 `Document`가 크고 유사도 검색의 품질을 개선하고 LLM에 전송된 프롬프트의 크기와 비용을 줄이기 위해
더 작은 `TextSegment`로 분할하려는 경우 유용합니다.

선택적으로, `EmbeddingStoreIngestor`는 지정된 `TextSegmentTransformer`를 사용하여 `TextSegment`를 변환할 수 있습니다.
이것은 임베딩하기 전에 `TextSegment`를 정리, 보강 또는 포맷하려는 경우 유용합니다.

예시:
```java
EmbeddingStoreIngestor ingestor = EmbeddingStoreIngestor.builder()

    // 나중에 필터링할 수 있도록 각 Document에 userId 메타데이터 항목 추가
    .documentTransformer(document -> {
        document.metadata().put("userId", "12345");
        return document;
    })

    // 각 Document를 200개 토큰 중첩으로 1000개 토큰씩의 TextSegment로 분할
    .documentSplitter(DocumentSplitters.recursive(1000, 200, new OpenAiTokenCountEstimator("gpt-4o-mini")))

    // 검색 품질을 개선하기 위해 각 TextSegment에 Document의 이름 추가
    .textSegmentTransformer(textSegment -> TextSegment.from(
            textSegment.metadata().getString("file_name") + "\n" + textSegment.text(),
            textSegment.metadata()
    ))

    .embeddingModel(embeddingModel)
    .embeddingStore(embeddingStore)
    .build();
```


## Naive RAG

문서가 수집된 후(이전 섹션 참조), naive RAG 기능을 활성화하기 위해
`EmbeddingStoreContentRetriever`를 생성할 수 있습니다.

[AI Services](/tutorials/ai-services)를 사용할 때, naive RAG는 다음과 같이 구성할 수 있습니다:
```java
ContentRetriever contentRetriever = EmbeddingStoreContentRetriever.builder()
    .embeddingStore(embeddingStore)
    .embeddingModel(embeddingModel)
    .maxResults(5)
    .minScore(0.75)
    .build();

Assistant assistant = AiServices.builder(Assistant.class)
    .chatModel(model)
    .contentRetriever(contentRetriever)
    .build();
```

[Naive RAG 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_2_naive/Naive_RAG_Example.java)


## Advanced RAG

Advanced RAG는 LangChain4j에서 다음 핵심 구성 요소로 구현할 수 있습니다:
- `QueryTransformer`
- `QueryRouter`
- `ContentRetriever`
- `ContentAggregator`
- `ContentInjector`

다음 다이어그램은 이러한 구성 요소가 함께 작동하는 방식을 보여줍니다:
![](/img/advanced-rag.png)

프로세스는 다음과 같습니다:
1. 사용자가 `UserMessage`를 생성하고, 이것은 `Query`로 변환됩니다
2. `QueryTransformer`가 `Query`를 하나 또는 여러 개의 `Query`로 변환합니다
3. 각 `Query`는 `QueryRouter`에 의해 하나 이상의 `ContentRetriever`로 라우팅됩니다
4. 각 `ContentRetriever`는 각 `Query`에 대해 관련 `Content`를 검색합니다
5. `ContentAggregator`는 모든 검색된 `Content`를 단일 최종 순위 리스트로 결합합니다
6. 이 `Content` 리스트가 원본 `UserMessage`에 주입됩니다
7. 마지막으로, 원본 쿼리와 주입된 관련 콘텐츠를 포함한 `UserMessage`가 LLM으로 전송됩니다

각 구성 요소의 자세한 내용은 Javadoc을 참조하세요.

### Retrieval Augmentor

`RetrievalAugmentor`는 RAG 파이프라인의 진입점입니다.
다양한 소스에서 검색된 관련 `Content`로
`ChatMessage`를 증강시키는 역할을 담당합니다.

`RetrievalAugmentor`의 인스턴스는 [AI Service](/tutorials/ai-services) 생성 중에 지정할 수 있습니다:
```java
Assistant assistant = AiServices.builder(Assistant.class)
    ...
    .retrievalAugmentor(retrievalAugmentor)
    .build();
```
AI Service가 호출될 때마다 지정된 `RetrievalAugmentor`가
현재 `UserMessage`를 증강시키기 위해 호출됩니다.

기본 구현체인 `RetrievalAugmentor`를 사용하거나
(아래에 설명됨) 사용자 정의 구현체를 만들 수 있습니다.

### Default Retrieval Augmentor

LangChain4j는 `RetrievalAugmentor` 인터페이스의 기본 제공 구현체를 제공합니다:
`DefaultRetrievalAugmentor`는 대부분의 RAG 사용 사례에 적합해야 합니다.
[이 글](https://blog.langchain.dev/deconstructing-rag)과
[이 논문](https://arxiv.org/abs/2312.10997)에서 영감을 받았습니다.
개념을 더 잘 이해하기 위해 이러한 리소스를 검토하는 것이 좋습니다.

### Query
`Query`는 RAG 파이프라인에서 사용자 쿼리를 나타냅니다.
쿼리의 텍스트와 쿼리 메타데이터를 포함합니다.

#### Query Metadata
`Query` 내부의 `Metadata`는 RAG 파이프라인의 다양한 구성 요소에서
유용할 수 있는 정보를 포함합니다. 예를 들어:
- `Metadata.userMessage()` - 증강되어야 할 원본 `UserMessage`
- `Metadata.chatMemoryId()` - `@MemoryId` 어노테이션이 달린 메서드 매개변수의 값. 자세한 내용은 [여기](/tutorials/ai-services/#chat-memory). 이것은 사용자를 식별하고 검색 중에 액세스 제한이나 필터를 적용하는 데 사용될 수 있습니다.
- `Metadata.chatMemory()` - 모든 이전 `ChatMessage`. 이것은 `Query`가 질문된 컨텍스트를 이해하는 데 도움이 될 수 있습니다.
- `Metadata.invocationParameters()` - AI Service를 호출할 때 지정할 수 있는 `InvocationParameters`를 포함합니다:

```java
interface Assistant {
    String chat(@UserMessage String userMessage, InvocationParameters parameters);
}

InvocationParameters parameters = InvocationParameters.from(Map.of("userId", "12345"));
String response = assistant.chat("Hello", parameters);
```

`InvocationParameters`는 다음과 같은 다른 AI Service 구성 요소 내에서도 액세스할 수 있습니다:
- [`@Tool` 어노테이션이 달린 메서드](/tutorials/tools#invocationparameters)
- [`ToolProvider`](/tutorials/tools#specifying-tools-dynamically): `ToolProviderRequest` 내부에서
- [`ToolArgumentsErrorHandler`](/tutorials/tools#handling-tool-arguments-errors)
  및 [`ToolExecutionErrorHandler`](https://docs.langchain4j.dev/tutorials/tools#handling-tool-execution-errors):
  `ToolErrorContext` 내부에서

매개변수는 가변이고 스레드 안전한 `Map`에 저장됩니다.

데이터는 AI Service의 단일 호출 중에 `InvocationParameters` 내부에서
AI Service 구성 요소 간에 전달될 수 있습니다
(예를 들어, 한 RAG 구성 요소에서 다른 RAG 구성 요소로 또는 RAG 구성 요소에서 도구로).

### Query Transformer
`QueryTransformer`는 주어진 `Query`를 하나 또는 여러 개의 `Query`로 변환합니다.
목표는 원본 `Query`를 수정하거나 확장하여 검색 품질을 향상시키는 것입니다.

검색을 개선하는 알려진 접근 방식은 다음과 같습니다:
- 쿼리 압축
- 쿼리 확장
- 쿼리 다시 쓰기
- Step-back prompting
- 가상 문서 임베딩 (HyDE)

자세한 내용은 [여기](https://blog.langchain.dev/query-transformations/)에서 찾을 수 있습니다.

#### Default Query Transformer
`DefaultQueryTransformer`는 `DefaultRetrievalAugmentor`에서 사용되는 기본 구현체입니다.
`Query`를 수정하지 않고 그대로 통과시킵니다.

#### Compressing Query Transformer
`CompressingQueryTransformer`는 LLM을 사용하여 주어진 `Query`와
이전 대화를 독립적인 `Query`로 압축합니다.
이것은 사용자가 이전 질문이나 답변의 정보를 참조하는
후속 질문을 할 수 있을 때 유용합니다.

다음은 예시입니다:
```
사용자: John Doe에 대해 알려주세요
AI: John Doe는 ...
사용자: 그는 어디서 살았나요?
```
`그는 어디서 살았나요?`라는 쿼리 자체로는 필요한 정보를 검색할 수 없습니다.
John Doe에 대한 명시적인 참조가 없어 `그`가 누구를 가리키는지 불분명하기 때문입니다.

`CompressingQueryTransformer`를 사용하면 LLM이 전체 대화를 읽고
`그는 어디서 살았나요?`를 `John Doe는 어디서 살았나요?`로 변환합니다.

#### Expanding Query Transformer
`ExpandingQueryTransformer`는 LLM을 사용하여 주어진 `Query`를 여러 `Query`로 확장합니다.
이것은 LLM이 다양한 방식으로 `Query`를 다시 표현하고 재구성할 수 있기 때문에 유용하며,
이는 더 많은 관련 콘텐츠를 검색하는 데 도움이 됩니다.

### Content
`Content`는 사용자 `Query`와 관련된 콘텐츠를 나타냅니다.
현재는 텍스트 콘텐츠(즉, `TextSegment`)로 제한되어 있지만,
향후에는 다른 모달리티(예: 이미지, 오디오, 비디오 등)를 지원할 수 있습니다.

### Content Retriever
`ContentRetriever`는 주어진 `Query`를 사용하여 기본 데이터 소스에서 `Content`를 검색합니다.
기본 데이터 소스는 사실상 무엇이든 될 수 있습니다:
- 임베딩 스토어
- 전문 검색 엔진
- 벡터 및 전문 검색의 하이브리드
- 웹 검색 엔진
- 지식 그래프
- SQL 데이터베이스
- 기타

`ContentRetriever`가 반환하는 `Content` 리스트는 가장 높은 것부터 가장 낮은 것까지 관련성에 따라 정렬됩니다.

#### Embedding Store Content Retriever
`EmbeddingStoreContentRetriever`는 `Query`를 임베드하기 위해 `EmbeddingModel`을 사용하여
`EmbeddingStore`에서 관련 `Content`를 검색합니다.

다음은 예시입니다:
```java
EmbeddingStore embeddingStore = ...
EmbeddingModel embeddingModel = ...

ContentRetriever contentRetriever = EmbeddingStoreContentRetriever.builder()
    .embeddingStore(embeddingStore)
    .embeddingModel(embeddingModel)
    .maxResults(3)
     // maxResults는 쿼리에 따라 동적으로 지정할 수도 있습니다
    .dynamicMaxResults(query -> 3)
    .minScore(0.75)
     // minScore는 쿼리에 따라 동적으로 지정할 수도 있습니다
    .dynamicMinScore(query -> 0.75)
    .filter(metadataKey("userId").isEqualTo("12345"))
    // filter는 쿼리에 따라 동적으로 지정할 수도 있습니다
    .dynamicFilter(query -> {
        String userId = query.metadata().invocationParameters().get("userId");
        return metadataKey("userId").isEqualTo(userId);
    })
    .build();

interface Assistant {
    String chat(@UserMessage String userMessage, InvocationParameters parameters);
}

InvocationParameters parameters = InvocationParameters.from(Map.of("userId", "12345"));
String response = assistant.chat("Hello", parameters);
```

#### Web Search Content Retriever
`WebSearchContentRetriever`는 `WebSearchEngine`을 사용하여 웹에서 관련 `Content`를 검색합니다.

지원되는 모든 `WebSearchEngine` 통합은 [여기에서 찾을 수 있습니다](/category/web-search-engines).

다음은 예시입니다:
```java
WebSearchEngine googleSearchEngine = GoogleCustomWebSearchEngine.builder()
        .apiKey(System.getenv("GOOGLE_API_KEY"))
        .csi(System.getenv("GOOGLE_SEARCH_ENGINE_ID"))
        .build();

ContentRetriever contentRetriever = WebSearchContentRetriever.builder()
        .webSearchEngine(googleSearchEngine)
        .maxResults(3)
        .build();
```
전체 예제는 [여기](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_08_Advanced_RAG_Web_Search_Example.java)에서 찾을 수 있습니다.

#### SQL Database Content Retriever
`SqlDatabaseContentRetriever`는 `langchain4j-experimental-sql` 모듈에서 찾을 수 있는
`ContentRetriever`의 실험적 구현체입니다.

`DataSource`와 LLM을 사용하여 주어진 자연어 `Query`에 대한
SQL 쿼리를 생성하고 실행합니다.

자세한 내용은 `SqlDatabaseContentRetriever`의 javadoc을 참조하세요.

[예제](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_10_Advanced_RAG_SQL_Database_Retreiver_Example.java)는 여기에 있습니다.

#### Azure AI Search Content Retriever
`AzureAiSearchContentRetriever`는 [Azure AI Search](https://azure.microsoft.com/en-us/products/ai-services/ai-search)와의
통합입니다.
전문 검색, 벡터 검색, 하이브리드 검색과 리랭킹을 지원합니다.
`langchain4j-azure-ai-search` 모듈에서 찾을 수 있습니다.
자세한 내용은 `AzureAiSearchContentRetriever` Javadoc을 참조하세요.

#### Neo4j Content Retriever
`Neo4jContentRetriever`는 [Neo4j](https://neo4j.com/) 그래프 데이터베이스와의 통합입니다.
자연어 쿼리를 Neo4j Cypher 쿼리로 변환하고
Neo4j에서 이러한 쿼리를 실행하여 관련 정보를 검색합니다.
`langchain4j-community-neo4j-retriever` 모듈에서 찾을 수 있습니다.

### Query Router
`QueryRouter`는 `Query`를 적절한 `ContentRetriever`로 라우팅하는 역할을 담당합니다.

#### Default Query Router
`DefaultQueryRouter`는 `DefaultRetrievalAugmentor`에서 사용되는 기본 구현체입니다.
각 `Query`를 구성된 모든 `ContentRetriever`로 라우팅합니다.

#### Language Model Query Router
`LanguageModelQueryRouter`는 LLM을 사용하여 주어진 `Query`를 어디로 라우팅할지 결정합니다.

### Content Aggregator
`ContentAggregator`는 다음으로부터 여러 순위 리스트의 `Content`를 집계하는 역할을 담당합니다:
- 여러 `Query`들
- 여러 `ContentRetriever`들
- 둘 다

#### Default Content Aggregator
`DefaultContentAggregator`는 `ContentAggregator`의 기본 구현체로,
2단계 상호 순위 융합(RRF)을 수행합니다.
자세한 내용은 [`DefaultContentAggregator` Javadoc](https://javadoc.io/doc/dev.langchain4j/langchain4j-core/latest/dev/langchain4j/rag/content/aggregator/DefaultContentAggregator.html)을 참조하세요.

#### Re-Ranking Content Aggregator
`ReRankingContentAggregator`는 Cohere와 같은 `ScoringModel`을 사용하여 리랭킹을 수행합니다.
지원되는 점수 매기기(리랭킹) 모델의 전체 리스트는
[여기](https://docs.langchain4j.dev/category/scoring-reranking-models)에서 찾을 수 있습니다.
자세한 내용은 [`ReRankingContentAggregator` Javadoc](https://javadoc.io/doc/dev.langchain4j/langchain4j-core/latest/dev/langchain4j/rag/content/aggregator/ReRankingContentAggregator.html)을 참조하세요.

### Content Injector

`ContentInjector`는 `ContentAggregator`가 반환한 `Content`를 `UserMessage`에 주입하는 역할을 담당합니다.

#### Default Content Injector

`DefaultContentInjector`는 `ContentInjector`의 기본 구현체로,
`Answer using the following information:`이라는 접두사와 함께 `Content`를
`UserMessage`의 끝에 단순히 추가합니다.

`Content`가 `UserMessage`에 주입되는 방법을 3가지 방법으로 사용자 정의할 수 있습니다:
- 기본 `PromptTemplate` 재정의:
```java
RetrievalAugmentor retrievalAugmentor = DefaultRetrievalAugmentor.builder()
    .contentInjector(DefaultContentInjector.builder()
        .promptTemplate(PromptTemplate.from("{{userMessage}}\n{{contents}}"))
        .build())
    .build();
```
`PromptTemplate`은 `{{userMessage}}`와 `{{contents}}` 변수를 포함해야 합니다.
- `DefaultContentInjector`를 확장하고 `format` 메서드 중 하나를 재정의
- 사용자 정의 `ContentInjector` 구현

`DefaultContentInjector`는 검색된 `Content.textSegment()`에서 `Metadata` 항목을 주입하는 것도 지원합니다:
```java
DefaultContentInjector.builder()
    .metadataKeysToInclude(List.of("source"))
    .build()
```
이 경우, `TextSegment.text()`는 "content: " 접두사가 붙고,
`Metadata`의 각 값에는 키가 붙습니다.
최종 `UserMessage`는 다음과 같이 보입니다:
```
예약을 어떻게 취소할 수 있나요?

Answer using the following information:
content: 예약을 취소하려면 ...로 이동하세요
source: ./cancellation_procedure.html

content: 취소는 ...에 허용됩니다
source: ./cancellation_policy.html
```

### 병렬화

단일 `Query`와 단일 `ContentRetriever`만 있을 때,
`DefaultRetrievalAugmentor`는 동일한 스레드에서 쿼리 라우팅과 콘텐츠 검색을 수행합니다.
그렇지 않은 경우, 처리를 병렬화하기 위해 `Executor`가 사용됩니다.
기본적으로 수정된 (`keepAliveTime`이 60초 대신 1초) `Executors.newCachedThreadPool()`이
사용되지만, `DefaultRetrievalAugmentor`를 생성할 때 사용자 정의 `Executor` 인스턴스를 제공할 수 있습니다:
```java
DefaultRetrievalAugmentor.builder()
        ...
        .executor(executor)
        .build;
```


## 출처 접근

[AI Services](/tutorials/ai-services)를 사용할 때
메시지를 증강하는 데 사용된 출처(검색된 `Content`)에 접근하려면,
반환 타입을 `Result` 클래스로 감싸면 쉽게 할 수 있습니다:
```java
interface Assistant {

    Result<String> chat(String userMessage);
}

Result<String> result = assistant.chat("LangChain4j로 Easy RAG를 수행하는 방법은?");

String answer = result.content();
List<Content> sources = result.sources();
```

스트리밍할 때는 `onRetrieved()` 메서드를 사용하여 `Consumer<List<Content>>`를 지정할 수 있습니다:
```java
interface Assistant {

    TokenStream chat(String userMessage);
}

assistant.chat("LangChain4j로 Easy RAG를 수행하는 방법은?")
    .onRetrieved((List<Content> sources) -> ...)
    .onPartialResponse(...)
    .onCompleteResponse(...)
    .onError(...)
    .start();
```


## 예제

- [Easy RAG](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_1_easy/Easy_RAG_Example.java)
- [Naive RAG](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_2_naive/Naive_RAG_Example.java)
- [Advanced RAG with Query Compression](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_01_Advanced_RAG_with_Query_Compression_Example.java)
- [Advanced RAG with Query Routing](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_02_Advanced_RAG_with_Query_Routing_Example.java)
- [Advanced RAG with Re-Ranking](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_03_Advanced_RAG_with_ReRanking_Example.java)
- [Advanced RAG with Including Metadata](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_04_Advanced_RAG_with_Metadata_Example.java)
- [Advanced RAG with Metadata Filtering](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_05_Advanced_RAG_with_Metadata_Filtering_Examples.java)
- [Advanced RAG with multiple Retrievers](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_07_Advanced_RAG_Multiple_Retrievers_Example.java)
- [Advanced RAG with Web Search](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_08_Advanced_RAG_Web_Search_Example.java)
- [Advanced RAG with SQL Database](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_10_Advanced_RAG_SQL_Database_Retreiver_Example.java)
- [Skipping Retrieval](https://github.com/langchain4j/langchain4j-examples/blob/main/rag-examples/src/main/java/_3_advanced/_06_Advanced_RAG_Skip_Retrieval_Example.java)
- [RAG + Tools](https://github.com/langchain4j/langchain4j-examples/blob/main/customer-support-agent-example/src/test/java/dev/langchain4j/example/CustomerSupportAgentIT.java)
- [Loading Documents](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/DocumentLoaderExamples.java)
