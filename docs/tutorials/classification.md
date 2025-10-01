---
sidebar_position: 13
---

# 분류

## **개요**
이 문서는 Java에서 **LangChain4j**를 사용한 분류 시스템 구현을 제공합니다. 분류는 **감정 분석, 의도 감지,** 그리고 **개체 인식**과 같은 사전 정의된 레이블로 텍스트를 분류하는 데 필수적입니다.

이 예제는 LangChain4j의 AI 기반 서비스를 사용한 **감정 분류**를 보여줍니다.

---

## **감정 분류 서비스**
감정 분류 시스템은 입력 텍스트를 다음 **감정 카테고리** 중 하나로 분류합니다:
- **POSITIVE**
- **NEUTRAL**
- **NEGATIVE**

### **구현**
```java
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openai.OpenAiChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.UserMessage;

public class SentimentClassification {

    // OpenAI를 사용하여 채팅 모델 초기화
    static ChatModel chatModel = OpenAiChatModel.withApiKey("YOUR_OPENAI_API_KEY");

    // Sentiment 열거형 정의
    enum Sentiment {
        POSITIVE, NEUTRAL, NEGATIVE
    }

    // AI 기반 감정 분석기 인터페이스 정의
    interface SentimentAnalyzer {

        @UserMessage("{{it}}의 감정을 분석하세요")
        Sentiment analyzeSentimentOf(String text);

        @UserMessage("{{it}}이 긍정적인 감정을 가지고 있나요?")
        boolean isPositive(String text);
    }

    public static void main(String[] args) {

        // AI 기반 감정 분석기 인스턴스 생성
        SentimentAnalyzer sentimentAnalyzer = AiServices.create(SentimentAnalyzer.class, chatModel);

        // 감정 분석 예제
        Sentiment sentiment = sentimentAnalyzer.analyzeSentimentOf("I love this product!");
        System.out.println(sentiment); // 예상 출력: POSITIVE

        boolean positive = sentimentAnalyzer.isPositive("This is a terrible experience.");
        System.out.println(positive); // 예상 출력: false
    }
}
```

---

## **구성 요소 설명**

### **1. 채팅 모델 초기화**
```java
static ChatModel chatModel = OpenAiChatModel.withApiKey("YOUR_OPENAI_API_KEY");
```
- 자연어 텍스트를 처리하기 위한 **OpenAI 채팅 모델**을 초기화합니다.
- `"YOUR_OPENAI_API_KEY"`를 실제 OpenAI API 키로 교체하세요.

### **2. 감정 카테고리 정의**
```java
enum Sentiment {
    POSITIVE, NEUTRAL, NEGATIVE
}
```
- `Sentiment` 열거형은 가능한 감정 분류를 나타냅니다.

### **3. AI 기반 감정 분석기 생성**
```java
interface SentimentAnalyzer {

    @UserMessage("{{it}}의 감정을 분석하세요")
    Sentiment analyzeSentimentOf(String text);

    @UserMessage("{{it}}이 긍정적인 감정을 가지고 있나요?")
    boolean isPositive(String text);
}
```
- 이 인터페이스는 두 개의 AI 기반 메서드를 정의합니다:
    - `analyzeSentimentOf(String text)`: 주어진 텍스트를 **POSITIVE, NEUTRAL,** 또는 **NEGATIVE**로 분류합니다.
    - `isPositive(String text)`: 텍스트가 긍정적인 감정을 가지면 `true`를 반환하고, 그렇지 않으면 `false`를 반환합니다.

### **4. AI 서비스 인스턴스 생성**
```java
SentimentAnalyzer sentimentAnalyzer = AiServices.create(SentimentAnalyzer.class, chatModel);
```
- `AiServices.create()`는 AI 모델을 사용하여 `SentimentAnalyzer` 인터페이스를 동적으로 구현합니다.

### **5. 감정 분석 실행**
```java
Sentiment sentiment = sentimentAnalyzer.analyzeSentimentOf("I love this product!");
System.out.println(sentiment); // 출력: POSITIVE

boolean positive = sentimentAnalyzer.isPositive("This is a terrible experience.");
System.out.println(positive); // 출력: false
```
- AI 모델은 주어진 텍스트를 사전 정의된 감정 카테고리 중 하나로 분류합니다.
- `isPositive()` 메서드는 불린 결과를 제공합니다.

---

## **사용 사례**
이 감정 분류 서비스는 다음을 포함한 다양한 애플리케이션에서 사용할 수 있습니다:

✅ **고객 피드백 분석**: 고객 리뷰를 긍정적, 중립적 또는 부정적으로 분류합니다.
✅ **소셜 미디어 모니터링**: 소셜 미디어 댓글의 감정 추세를 분석합니다.
✅ **챗봇 응답**: 더 나은 응답을 제공하기 위해 사용자 감정을 이해합니다.


## 예제

- [LLM을 사용한 분류 예제](https://github.com/langchain4j/langchain4j-examples/blob/5c5fc14613101a84fe32b39200e30701fec45194/other-examples/src/main/java/OtherServiceExamples.java#L27)
- [임베딩을 사용한 분류 예제](https://github.com/langchain4j/langchain4j-examples/blob/main/other-examples/src/main/java/embedding/classification/EmbeddingModelTextClassifierExample.java)
