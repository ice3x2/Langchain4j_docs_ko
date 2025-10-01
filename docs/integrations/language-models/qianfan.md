---
sidebar_position: 18
---

# Qianfan

[바이두 스마트 클라우드 치엔판 대규모 모델](https://console.bce.baidu.com/qianfan/ais/console/applicationConsole/application)
![image](https://github.com/langchain4j/langchain4j/assets/95265298/600f8006-4484-4a75-829c-c8c16a3130c2)


## Maven 의존성

일반 Java 또는 Spring Boot 애플리케이션에서 DashScope를 LangChain4j와 함께 사용할 수 있습니다.

### 일반 Java

:::note
`1.0.0-alpha1`부터 `langchain4j-qianfan`은 `langchain4j-community`로 마이그레이션되었으며 `langchain4j-community-qianfan`으로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-qianfan</artifactId>
    <version>${이전 버전}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-qianfan</artifactId>
    <version>${최신 버전}</version>
</dependency>
```

### Spring Boot

:::note
`1.0.0-alpha1`부터 `langchain4j-qianfan-spring-boot-starter`는 `langchain4j-community`로 마이그레이션되었으며
`langchain4j-community-qianfan-spring-boot-starter`로 이름이 변경되었습니다.
:::

`1.0.0-alpha1` 이전:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-qianfan-spring-boot-starter</artifactId>
    <version>${이전 버전}</version>
</dependency>
```

`1.0.0-alpha1` 이후:

```xml

<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-community-qianfan-spring-boot-starter</artifactId>
    <version>${최신 버전}</version>
</dependency>
```

또는 BOM을 사용하여 일관된 의존성 관리를 할 수 있습니다:

```xml

<dependencyManagement>
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-community-bom</artifactId>
        <version>${최신 버전}</version>
        <type>pom</type>
        <scope>import</scope>
    </dependency>
</dependencyManagement>
```

## QianfanChatModel

[치엔판의 모든 모델 및 결제 상태](https://console.bce.baidu.com/qianfan/ais/console/onlineService)
```java
QianfanChatModel model = QianfanChatModel.builder()
        .apiKey("apiKey")
        .secretKey("secretKey")
        .modelName("Yi-34B-Chat") // 무료 모델명
        .build();

String answer = model.chat("레이쥔");

System.out.println(answer);
```
### 사용자 정의

```java
QianfanChatModel model = QianfanChatModel.builder()
    .baseUrl(...)
    .apiKey(...)
    .secretKey(...)
    .temperature(...)
    .maxRetries(...)
    .topP(...)
    .modelName(...)
    .endpoint(...)
    .responseFormat(...)
    .penaltyScore(...)
    .logRequests(...)
    .logResponses()
    .build();
```

위의 일부 매개변수에 대한 설명은 [여기](https://console.bce.baidu.com/tools/?u=qfdc#/api?product=QIANFAN&project=%E5%8D%83%E5%B8%86%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%B9%B3%E5%8F%B0&parent=Yi-34B-Chat&api=rpc%2F2.0%2Fai_custom%2Fv1%2Fwenxinworkshop%2Fchat%2Fyi_34b_chat&method=post)를 참조하세요.
### 함수들
**IAiService(중점)**
```java
public interface IAiService {
    /**
     * Ai Services는 더 간단하고 유연한 대안을 제공합니다. 자체 API(하나 이상의 메서드를 가진 Java 인터페이스)를 정의할 수 있으며,
     * 이에 대한 구현이 제공됩니다.
     * @param userMessage
     * @return String
     */
    String chat(String userMessage);
}
```
#### QianfanChatWithOnePersonMemory (한 사람과의 대화 메모리)

```java

  QianfanChatModel model = QianfanChatModel.builder()
          .apiKey("apiKey")
          .secretKey("secretKey")
          .modelName("Yi-34B-Chat")
          .build();
  /* MessageWindowChatMemory
     슬라이딩 윈도우로 작동하여 가장 최근의 N개 메시지를 유지하고 더 이상 맞지 않는 오래된 메시지를 제거합니다.
     그러나 각 메시지는 다양한 수의 토큰을 포함할 수 있으므로 MessageWindowChatMemory는 주로 빠른 프로토타이핑에 유용합니다.
     최신 n개의 메시지를 보존합니다(응답 포함)
   */
  /* TokenWindowChatMemory
    슬라이딩 윈도우로 작동하지만 가장 최근의 N개 토큰을 유지하는 데 중점을 두며 필요에 따라 오래된 메시지를 제거합니다. 메시지는 분할할 수 없습니다.
    메시지가 맞지 않으면 완전히 제거됩니다.
    MessageWindowChatMemory는 각 ChatMessage의 토큰을 계산하기 위해 TokenCountEstimator가 필요합니다.
  */
  ChatMemory chatMemory = MessageWindowChatMemory.builder()
          .maxMessages(10)
          .build();

  IAiService assistant = AiServices.builder(IAiService.class)
          .chatModel(model) // 모델
          .chatMemory(chatMemory)  // 메모리
          .build();
        String answer = assistant.chat("안녕하세요, 제 이름은 샤오유입니다");
        System.out.println(answer); // 안녕하세요 샤오유님!******

        String answerWithName = assistant.chat("제 이름이 뭐예요?");
        System.out.println(answerWithName); // 당신의 이름은 샤오유입니다.******

        String answer1 = assistant.chat("저는 축구하는 것을 좋아해요.");
        System.out.println(answer1); // 답변

        String answer2 = assistant.chat("맛있는 음식을 먹으러 가고 싶어요.");
        System.out.println(answer2); // 답변

        String answerWithLike = assistant.chat("제가 좋아하는 것이 뭐예요?");
        System.out.println(answerWithLike);//축구하기.******
```

#### QianfanChatWithMorePersonMemory (여러 사람과의 대화 메모리)

```java
  QianfanChatModel model = QianfanChatModel.builder()
          .apiKey("apiKey")
          .secretKey("secretKey")
          .modelName("Yi-34B-Chat")
          .build();
  IAiService assistant = AiServices.builder(IAiService.class)
          .chatModel(model)         // 모델
          .chatMemoryProvider(memoryId -> MessageWindowChatMemory.withMaxMessages(10)) // chatMemory
          .build();

  String answer = assistant.chat(1,"안녕하세요, 제 이름은 샤오유입니다");
  System.out.println(answer); // 안녕하세요 샤오유님!******
  String answer1 = assistant.chat(2,"안녕하세요, 제 이름은 샤오미입니다");
  System.out.println(answer1); // 안녕하세요 샤오미님!******

  String answerWithName1 = assistant.chat(1,"제 이름이 뭐예요?");
  System.out.println(answerWithName1); // 당신의 이름은 샤오유입니다.
  String answerWithName2 = assistant.chat(2,"제 이름이 뭐예요?");
  System.out.println(answerWithName2); // 당신의 이름은 샤오미입니다.
```

#### QianfanChatWithPersistentMemory(영구 저장 대화 메모리)

```xml
    <dependency>
        <groupId>org.mapdb</groupId>
        <artifactId>mapdb</artifactId>
        <version>3.1.0</version>
    </dependency>
```
```java
class PersistentChatMemoryStore implements ChatMemoryStore {
    private final DB db = DBMaker.fileDB("chat-memory.db").transactionEnable().make();
    private final Map<String, String> map = db.hashMap("messages", STRING, STRING).createOrOpen();

    @Override
    public List<ChatMessage> getMessages(Object memoryId) {
        String json = map.get((String) memoryId);
        return messagesFromJson(json);
    }

    @Override
    public void updateMessages(Object memoryId, List<ChatMessage> messages) {
        String json = messagesToJson(messages);
        map.put((String) memoryId, json);
        db.commit();
    }

    @Override
    public void deleteMessages(Object memoryId) {
        map.remove((String) memoryId);
        db.commit();
    }
}

class PersistentChatMemoryTest{
  public void test(){
    QianfanChatModel chatModel = QianfanChatModel.builder()
            .apiKey("apiKey")
            .secretKey("secretKey")
            .modelName("Yi-34B-Chat")
            .build();

    ChatMemory chatMemory = MessageWindowChatMemory.builder()
            .maxMessages(10)
            .chatMemoryStore(new PersistentChatMemoryStore())
            .build();

    IAiService assistant = AiServices.builder(IAiService.class)
            .chatModel(chatModel)
            .chatMemory(chatMemory)
            .build();

    String answer = assistant.chat("제 이름은 샤오유입니다");
    System.out.println(answer);
    // 한 번 실행한 후 위를 주석 처리하고 아래를 실행하세요
    // String answerWithName = assistant.chat("제 이름이 뭐예요?");
    // System.out.println(answerWithName);
  }
}

```

#### QianfanStreamingChatModel(스트리밍 응답)
LLM은 한 번에 하나의 토큰씩 텍스트를 생성하므로, 많은 LLM 제공업체는 전체 텍스트가 생성될 때까지 기다리는 대신 응답을 토큰별로 스트리밍하는 방법을 제공합니다. 이는 사용자가 알 수 없는 시간을 기다릴 필요가 없고 거의 즉시 응답을 읽기 시작할 수 있기 때문에 사용자 경험을 크게 향상시킵니다.

다음은 StreamingChatResponseHandler를 통한 구현 예시입니다:
```java
  QianfanStreamingChatModel qianfanStreamingChatModel = QianfanStreamingChatModel.builder()
          .apiKey("apiKey")
          .secretKey("secretKey")
          .modelName("Yi-34B-Chat")
          .build();

  qianfanStreamingChatModel.chat(userMessage, new StreamingChatResponseHandler() {

        @Override
        public void onPartialResponse(String partialResponse) {
            System.out.print(partialResponse);
        }
        @Override
        public void onCompleteResponse(ChatResponse completeResponse) {
            System.out.println("전체 응답: " + completeResponse);
        }
        @Override
        public void onError(Throwable throwable) {
            throwable.printStackTrace();
        }
  });
```
다음은 TokenStream을 통한 다른 구현 예시입니다:
```java
  QianfanStreamingChatModel qianfanStreamingChatModel = QianfanStreamingChatModel.builder()
          .apiKey("apiKey")
          .secretKey("secretKey")
          .modelName("Yi-34B-Chat")
          .build();
  IAiService assistant = AiServices.create(IAiService.class, qianfanStreamingChatModel);

  TokenStream tokenStream = assistant.chatInTokenStream("이야기를 하나 들려주세요.");
  tokenStream.onPartialResponse(System.out::println)
          .onError(Throwable::printStackTrace)
          .start();
```
#### QianfanRAG

프로그램은 자동으로 일치하는 콘텐츠와 사용자 질문을 하나의 프롬프트로 조합하여 대규모 언어 모델에 질문하고, 대규모 언어 모델이 답변을 반환합니다.

LangChain4j는 RAG를 시작하기 가능한 한 쉽게 만드는 "Easy RAG" 기능을 제공합니다. 임베딩에 대해 배우거나, 벡터 스토어를 선택하거나, 올바른 임베딩 모델을 찾거나, 문서를 파싱하고 분할하는 방법을 알아낼 필요가 없습니다. 문서를 가리키기만 하면 LangChain4j가 마법을 부립니다.

- 의존성 가져오기: langchain4j-easy-rag
```xml
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-easy-rag</artifactId>
    <version>1.6.0-beta12</version>
</dependency>
```
- 사용
```java

  QianfanChatModel chatModel = QianfanChatModel.builder()
        .apiKey(API_KEY)
        .secretKey(SECRET_KEY)
        .modelName("Yi-34B-Chat")
        .build();
  // 디렉토리의 모든 파일, txt가 더 빠른 것 같습니다
  List<Document> documents = FileSystemDocumentLoader.loadDocuments("/home/langchain4j/documentation");
  // 간단하게 하기 위해 메모리 내 저장소를 사용합니다:
  InMemoryEmbeddingStore<TextSegment> embeddingStore = new InMemoryEmbeddingStore<>();
  EmbeddingStoreIngestor.ingest(documents, embeddingStore);

  IAiService assistant = AiServices.builder(IAiService.class)
          .chatModel(chatModel)
          .chatMemory(MessageWindowChatMemory.withMaxMessages(10))
          .contentRetriever(EmbeddingStoreContentRetriever.from(embeddingStore))
          .build();

  String answer = assistant.chat("질문");
  System.out.println(answer);

```


## 예제

- [Qianfan 예제](https://github.com/langchain4j/langchain4j-community/tree/main/models/langchain4j-community-qianfan/src/test/java/dev/langchain4j/community/model/qianfan)