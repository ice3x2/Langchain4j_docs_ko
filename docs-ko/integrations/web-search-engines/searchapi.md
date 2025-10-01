---
sidebar_position: 2
---

# SearchAPI

[SearchAPI](https://www.searchapi.io/)는 실시간 SERP API입니다. Google, Google News, Bing, Bing News, Baidu, Google Scholar 또는 유기적 결과를 반환하는 기타 엔진에서 검색을 수행하는 데 사용할 수 있습니다.

## 사용법

### 의존성 설정

프로젝트의 `pom.xml`에 다음 의존성을 추가합니다:
```xml
<dependency>
  <groupId>dev.langchain4j</groupId>
  <artifactId>langchain4j-web-search-engine-searchapi</artifactId>
  <version>1.6.0-beta12</version>
</dependency>
```

또는 프로젝트의 `build.gradle`에:

```groovy
implementation 'dev.langchain4j:langchain4j-web-search-engine-searchapi:1.6.0-beta12'
```

### 예제 코드:

```java
import dev.langchain4j.memory.chat.MessageWindowChatMemory;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openai.OpenAiChatModel;
import dev.langchain4j.model.openai.OpenAiChatModelName;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.web.search.WebSearchTool;
import dev.langchain4j.web.search.searchapi.SearchApiEngine;
import dev.langchain4j.web.search.searchapi.SearchApiWebSearchEngine;

public class SearchApiTool {

    interface Assistant {
        @SystemMessage({
                "당신은 웹 검색 지원 에이전트입니다.",
                "아직 일어나지 않은 이벤트가 있다면",
                "반드시 사용자 쿼리로 웹 검색 요청을 생성하고",
                "웹 검색 도구를 사용하여 웹에서 유기적 웹 결과를 검색해야 합니다.",
                "최종 응답에 소스 링크를 포함하세요."
        })
        String answer(String userMessage);
    }

    private static final String SEARCHAPI_API_KEY = "YOUR_SEARCHAPI_KEY";
    private static final String OPENAI_API_KEY = "YOUR_OPENAI_KEY";

    public static void main(String[] args) {
        Map<String, Object> optionalParameters = new HashMap<>();
        optionalParameters.put("gl", "us");
        optionalParameters.put("hl", "en");
        optionalParameters.put("google_domain", "google.com");
        
        SearchApiWebSearchEngine searchEngine = SearchApiWebSearchEngine.builder()
                .apiKey(SEARCHAPI_API_KEY)
                .engine("google")
                .optionalParameters(optionalParameters)
                .build();
        ChatModel chatModel = OpenAiChatModel.builder()
                .apiKey(OPENAI_API_KEY)
                .modelName(OpenAiChatModelName.GPT_3_5_TURBO)
                .logRequests(true)
                .build();

        WebSearchTool webTool = WebSearchTool.from(searchEngine);

        Assistant assistant = AiServices.builder(Assistant.class)
                .chatModel(chatModel)
                .tools(webTool)
                .build();

        String answer = assistant.answer("다음 주에 가족이 마드리드를 방문하는데, 온 가족이 즐길 수 있는 최고의 관광 활동을 알려주세요");
        System.out.println(answer);
        /*
            마드리드에서 온 가족이 즐길 수 있는 최고의 관광 활동들입니다:

            1. **Parque del Retiro** - 가족이 자연과 다양한 활동을 즐길 수 있는 아름다운 공원입니다.
            2. **Prado Museum** - 어른과 아이 모두에게 매력적인 유명한 미술관입니다.
            3. **Mercado de San Miguel** - 맛있는 스페인 음식을 탐험하고 맛볼 수 있는 시장입니다.
            4. **Royal Palace** - 마드리드 왕궁의 웅장함을 탐험해보세요.
            5. **Plaza Mayor**와 **Puerta del Sol** - 활기찬 분위기의 역사적인 광장들입니다.
            6. **Santiago Bernabeu Stadium** - 스포츠 애호가와 축구 팬들에게 완벽합니다.
            7. **Gran Via** - 쇼핑, 엔터테인먼트, 관광으로 유명한 거리입니다.
            8. **National Archaeological Museum** - 고고학적 유물을 통해 스페인의 풍부한 역사를 발견하세요.
            9. **Templo de Debod** - 마드리드 중심부에 있는 고대 이집트 사원입니다.
         */
    }
}
```

### LangChain4j에서 사용 가능한 엔진

| SearchAPI 엔진                                             | 사용 가능 |
|-----------------------------------------------------------|-----------|
| [Google Web Search](https://www.searchapi.io/docs/google) | ✅         |
| [Google News](https://www.searchapi.io/docs/google-news)  | ✅         |
| [Bing](https://www.searchapi.io/docs/bing)                | ✅         |
| [Bing News](https://www.searchapi.io/docs/bing-news)      | ✅         |
| [Baidu](https://www.searchapi.io/docs/baidu)              | ✅         |

`organic_results` 배열을 반환하고 유기적 결과에 `title`, `link`, `snippet`이 있는 다른 엔진도 위에 나열되지 않았더라도 이 라이브러리에서 지원됩니다.
