---
sidebar_position: 7
---

# 에이전트와 에이전트형 AI

:::note
이 섹션에서는 `langchain4j-agentic` 모듈을 사용하여 에이전트형 AI 애플리케이션을 구축하는 방법을 설명합니다. 전체 모듈은 실험적이며 향후 릴리스에서 변경될 수 있음을 참고하세요.
:::

## 에이전트 시스템

AI 에이전트에 대한 보편적으로 합의된 정의는 없지만, 여러 신흥 패턴들이 더 복잡한 작업을 수행할 수 있는 AI 기반 애플리케이션을 만들기 위해 여러 AI 서비스의 기능을 조정하고 결합하는 방법을 보여줍니다. 이러한 패턴은 종종 "에이전트 시스템" 또는 "에이전트형 AI"라고 불립니다. 일반적으로 대규모 언어 모델(LLM)을 사용하여 작업 실행을 조율하고, 도구 사용을 관리하며, 상호작용 간의 컨텍스트를 유지합니다.

[Anthropic 연구원들이 발표한 최근 기사](https://www.anthropic.com/research/building-effective-agents)에 따르면, 이러한 에이전트 시스템 아키텍처는 워크플로우와 순수 에이전트라는 두 가지 주요 범주로 그룹화할 수 있습니다.

![](/img/workflow-vs-agents.png)

이 튜토리얼에서 다루는 `langchain4j-agentic` 모듈은 워크플로우 및 순수 에이전트형 AI 애플리케이션을 구축하는 데 도움이 되는 일련의 추상화와 유틸리티를 제공합니다. 워크플로우를 정의하고, 도구 사용을 관리하며, 다양한 LLM과의 상호작용 간 컨텍스트를 유지할 수 있습니다.

## LangChain4j의 에이전트

LangChain4j의 에이전트는 LLM을 사용하여 특정 작업 또는 작업 집합을 수행합니다. 에이전트는 일반 AI 서비스와 유사한 방식으로 단일 메서드를 가진 인터페이스로 정의할 수 있으며, `@Agent` 어노테이션을 추가하기만 하면 됩니다.

```java
public interface CreativeWriter {

    @UserMessage("""
            당신은 창의적인 작가입니다.
            주어진 주제에 대해 3문장 이하의
            짧은 이야기 초안을 생성하세요.
            이야기만 반환하고 다른 것은 포함하지 마세요.
            주제는 {{topic}}입니다.
            """)
    @Agent("주어진 주제를 기반으로 이야기를 생성합니다")
    String generateStory(@V("topic") String topic);
}
```

특히 다른 에이전트가 이 에이전트의 기능을 알고 언제 어떻게 사용할지에 대한 정보에 입각한 결정을 내려야 하는 순수 에이전트 패턴에서 사용될 경우, 해당 어노테이션과 함께 에이전트의 목적에 대한 간단한 설명을 제공하는 것이 좋습니다. 이 설명은 에이전트 빌더의 `description` 메서드를 사용하여 에이전트를 빌드할 때 프로그래밍 방식으로도 제공할 수 있습니다.

에이전트는 또한 에이전트 시스템 내에서 고유하게 식별되는 이름을 가져야 합니다. 이 이름은 `@Agent` 어노테이션에서 지정하거나 에이전트 빌더의 `name` 메서드를 사용하여 프로그래밍 방식으로 지정할 수 있습니다. 지정하지 않으면 `@Agent`로 어노테이션된 메서드의 이름에서 가져옵니다.

이제 `AgenticServices.agentBuilder()` 메서드를 사용하여 이 에이전트의 인스턴스를 빌드할 수 있으며, 인터페이스와 사용할 채팅 모델을 지정합니다. 

```java
CreativeWriter creativeWriter = AgenticServices
        .agentBuilder(CreativeWriter.class)
        .chatModel(myChatModel)
        .outputName("story")
        .build();
```

본질적으로 에이전트는 동일한 기능을 제공하는 일반 AI 서비스이지만, 다른 에이전트와 결합하여 더 복잡한 워크플로우와 에이전트 시스템을 만들 수 있는 기능이 있습니다.

AI 서비스와의 또 다른 주요 차이점은 `outputName` 매개변수의 존재입니다. 이는 에이전트 호출 결과가 저장될 공유 변수의 이름을 지정하는 데 사용되며, 동일한 에이전트 시스템의 다른 에이전트가 사용할 수 있도록 합니다. 또는 이 예제처럼 프로그래밍 방식 대신 `@Agent` 어노테이션에 직접 출력 이름을 선언할 수 있으므로 코드에서 생략하고 여기에 추가할 수 있습니다.

```java
@Agent(outputName = "story", description = "주어진 주제를 기반으로 이야기를 생성합니다")
```

`AgenticServices` 클래스는 `langchain4j-agentic` 프레임워크에서 사용 가능한 모든 종류의 에이전트를 생성하고 정의하는 일련의 정적 팩토리 메서드를 제공합니다.

## AgenticScope 소개

langchain4j-agentic 모듈은 에이전트 시스템에 참여하는 에이전트 간에 공유되는 데이터 컬렉션인 `AgenticScope` 개념을 도입합니다. `AgenticScope`는 공유 변수를 저장하는 데 사용되며, 에이전트가 생성한 결과를 전달하기 위해 쓰고 다른 에이전트가 작업 수행에 필요한 정보를 모으기 위해 읽을 수 있습니다. 이를 통해 에이전트가 효과적으로 협업하고 필요에 따라 정보와 결과를 공유할 수 있습니다.

`AgenticScope`는 또한 응답과 함께 모든 에이전트의 호출 시퀀스와 같은 다른 관련 정보를 자동으로 등록합니다. 에이전트 시스템의 메인 에이전트가 호출될 때 자동으로 생성되며 필요한 경우 콜백을 통해 프로그래밍 방식으로 제공됩니다. `AgenticScope`의 다양한 사용 가능성은 `langchain4j-agentic`에서 구현된 에이전트 패턴을 논의할 때 실제 예제와 함께 명확해질 것입니다.

## 워크플로우 패턴

`langchain4j-agentic` 모듈은 여러 에이전트를 프로그래밍 방식으로 조율하고 에이전트 워크플로우 패턴을 생성하는 일련의 추상화를 제공합니다. 이러한 패턴들은 더 복잡한 워크플로우를 만들기 위해 결합될 수 있습니다. 

### 순차 워크플로우

순차 워크플로우는 여러 에이전트가 차례대로 호출되며, 각 에이전트의 출력이 다음 에이전트의 입력으로 전달되는 가장 간단한 패턴입니다. 이 패턴은 특정 순서로 수행해야 하는 일련의 작업이 있을 때 유용합니다.

예를 들어, 앞서 정의한 `CreativeWriter` 에이전트를 특정 대상에게 더 잘 맞도록 생성된 이야기를 편집할 수 있는 `AudienceEditor` 에이전트로 보완하는 것이 좋습니다

```java
public interface AudienceEditor {

    @UserMessage("""
        당신은 전문 편집자입니다.
        다음 이야기를 분석하고 {{audience}} 대상 독자층에 더 잘 맞도록
        다시 작성하세요.
        이야기만 반환하고 다른 것은 포함하지 마세요.
        이야기는 "{{story}}"입니다.
        """)
    @Agent("주어진 대상에 맞게 이야기를 편집합니다")
    String editStory(@V("story") String story, @V("audience") String audience);
}
```

그리고 특정 스타일에 대해 동일한 작업을 수행하는 매우 유사한 `StyleEditor`도 있습니다.

```java
public interface StyleEditor {

    @UserMessage("""
        당신은 전문 편집자입니다.
        다음 이야기를 분석하고 {{style}} 스타일에 더 잘 맞고 일관성 있게 다시 작성하세요.
        이야기만 반환하고 다른 것은 포함하지 마세요.
        이야기는 "{{story}}"입니다.
        """)
    @Agent("주어진 스타일에 맞게 이야기를 편집합니다")
    String editStory(@V("story") String story, @V("style") String style);
}
```

이 에이전트의 입력 인자가 변수 이름으로 어노테이션되어 있다는 점에 주목하세요. 실제로 에이전트에 전달될 인자의 값은 직접 제공되지 않고 해당 이름을 가진 `AgenticScope` 공유 변수에서 가져옵니다. 이를 통해 에이전트는 워크플로우에서 이전 에이전트의 출력에 액세스할 수 있습니다. 에이전트 클래스가 `-parameters` 옵션을 활성화하여 컴파일되어 런타임에 메서드 매개변수의 이름을 유지하는 경우, `@V` 어노테이션을 생략할 수 있으며 변수 이름이 매개변수 이름에서 자동으로 추론됩니다.

이제 이 세 에이전트를 결합하는 순차 워크플로우를 생성할 수 있으며, 여기서 `CreativeWriter`의 출력이 `AudienceEditor`와 `StyleEditor` 모두의 입력으로 전달되고 최종 출력은 편집된 이야기가 됩니다.

```java
CreativeWriter creativeWriter = AgenticServices
        .agentBuilder(CreativeWriter.class)
        .chatModel(BASE_MODEL)
        .outputName("story")
        .build();

AudienceEditor audienceEditor = AgenticServices
        .agentBuilder(AudienceEditor.class)
        .chatModel(BASE_MODEL)
        .outputName("story")
        .build();

StyleEditor styleEditor = AgenticServices
        .agentBuilder(StyleEditor.class)
        .chatModel(BASE_MODEL)
        .outputName("story")
        .build();

UntypedAgent novelCreator = AgenticServices
        .sequenceBuilder()
        .subAgents(creativeWriter, audienceEditor, styleEditor)
        .outputName("story")
        .build();

Map<String, Object> input = Map.of(
        "topic", "용과 마법사",
        "style", "판타지",
        "audience", "젊은 성인"
);

String story = (String) novelCreator.invoke(input);
```

여기서 `novelCreator` 에이전트는 실제로 세 개의 하위 에이전트를 차례대로 호출하여 결합하는 순차 워크플로우를 구현하는 에이전트 시스템입니다. 이 에이전트의 정의가 타입이 지정된 인터페이스로 제공되지 않았으므로, 시퀀스 에이전트 빌더는 입력 맵으로 호출할 수 있는 일반 에이전트인 `UntypedAgent` 인스턴스를 반환합니다. 

```java
public interface UntypedAgent {
    @Agent
    Object invoke(Map<String, Object> input);
}
```

해당 입력 맵의 값은 `AgenticScope` 공유 변수로 복사되므로 하위 에이전트에서 액세스할 수 있습니다. `novelCreator` 에이전트의 출력도 "story"라는 이름의 `AgenticScope` 공유 변수에서 가져오며, 이는 소설 생성 및 편집 워크플로우 실행 중에 다른 모든 에이전트에 의해 이전에 다시 작성되었습니다.

선택적으로 워크플로우 에이전트에 타입이 지정된 인터페이스를 제공하여 강력한 타입의 입력 및 출력으로 호출할 수 있습니다. 이 경우 `UntypedAgent` 인터페이스를 다음과 같이 더 구체적인 인터페이스로 대체할 수 있습니다:

```java
public interface NovelCreator {

    @Agent
    String createNovel(@V("topic") String topic, @V("audience") String audience, @V("style") String style);
}
```

따라서 `novelCreator` 에이전트를 다음과 같이 생성하고 사용할 수 있습니다:

```java
NovelCreator novelCreator = AgenticServices
        .sequenceBuilder(NovelCreator.class)
        .subAgents(creativeWriter, audienceEditor, styleEditor)
        .outputName("story")
        .build();

String story = novelCreator.createNovel("용과 마법사", "젊은 성인", "판타지");
```

### 루프 워크플로우

LLM의 기능을 더 잘 활용하는 일반적인 방법은 이야기와 같은 텍스트를 편집하거나 개선할 수 있는 에이전트를 반복적으로 호출하여 반복적으로 개선하는 것입니다. 이는 특정 조건이 충족될 때까지 에이전트를 여러 번 호출하는 루프 워크플로우 패턴을 사용하여 달성할 수 있습니다.

`StyleScorer` 에이전트를 사용하여 스타일이 요구 사항과 얼마나 잘 일치하는지를 기반으로 점수를 생성할 수 있습니다.

```java
public interface StyleScorer {

    @UserMessage("""
            당신은 비평적인 리뷰어입니다.
            다음 이야기가 '{{style}}' 스타일과 얼마나 잘 일치하는지를 기준으로
            0.0에서 1.0 사이의 리뷰 점수를 주세요.
            점수만 반환하고 다른 것은 포함하지 마세요.

            이야기는: "{{story}}"
            """)
    @Agent("주어진 스타일과 이야기가 얼마나 잘 일치하는지 점수를 매깁니다")
    double scoreStyle(@V("story") String story, @V("style") String style);
}
```

그런 다음 이 에이전트를 `StyleEditor`와 함께 루프에서 사용하여 점수가 0.8과 같은 특정 임계값에 도달하거나 최대 반복 횟수에 도달할 때까지 이야기를 반복적으로 개선할 수 있습니다.

```java
StyleEditor styleEditor = AgenticServices
        .agentBuilder(StyleEditor.class)
        .chatModel(BASE_MODEL)
        .outputName("story")
        .build();

StyleScorer styleScorer = AgenticServices
        .agentBuilder(StyleScorer.class)
        .chatModel(BASE_MODEL)
        .outputName("score")
        .build();

UntypedAgent styleReviewLoop = AgenticServices
        .loopBuilder()
        .subAgents(styleScorer, styleEditor)
        .maxIterations(5)
        .exitCondition( agenticScope -> agenticScope.readState("score", 0.0) >= 0.8)
        .build();
```

여기서 `styleScorer` 에이전트는 출력을 "score"라는 이름의 `AgenticScope` 공유 변수에 쓰고, 동일한 변수가 루프의 종료 조건에서 액세스되고 평가됩니다.

`exitCondition` 메서드는 `Predicate<AgenticScope>`를 인자로 받으며, 기본적으로 각 에이전트 호출 후 평가되어 에이전트 호출 횟수를 최대한 줄이기 위해 조건이 만족되면 즉시 루프를 종료합니다. 그러나 `testExitAtLoopEnd(true)` 메서드로 루프 빌더를 구성하여 루프 끝에서만 종료 조건을 확인하여 해당 조건을 테스트하기 전에 모든 에이전트를 호출하도록 할 수도 있습니다. 또는 `exitCondition` 메서드는 현재 루프 반복의 카운터를 두 번째 인자로 받는 `BiPredicate<AgenticScope, Integer>`를 인자로 받을 수도 있습니다. 예를 들어 다음 루프 정의는:

```java
UntypedAgent styleReviewLoop = AgenticServices
        .loopBuilder()
        .subAgents(styleScorer, styleEditor)
        .maxIterations(5)
        .testExitAtLoopEnd(true)
        .exitCondition( (agenticScope, loopCounter) -> {
            double score = agenticScope.readState("score", 0.0);
            return loopCounter <= 3 ? score >= 0.8 : score >= 0.6;
        })
        .build();
```

처음 3번의 반복에서 점수가 최소 0.8이면 루프를 종료하고, 그렇지 않으면 품질 기대치를 낮춰 최소 0.6의 점수로 루프를 종료하며, 종료 조건이 충족된 후에도 `styleEditor` 에이전트를 마지막으로 한 번 더 호출하도록 강제합니다.

이 `styleReviewLoop`를 구성한 후, 단일 에이전트로 볼 수 있으며 `CreativeWriter` 에이전트와 시퀀스로 배치하여 `StyledWriter` 에이전트를 생성할 수 있습니다

```java
public interface StyledWriter {

    @Agent
    String writeStoryWithStyle(@V("topic") String topic, @V("style") String style);
}
```

이야기 생성과 스타일 리뷰 프로세스를 결합하는 더 복잡한 워크플로우를 구현합니다.

```java
CreativeWriter creativeWriter = AgenticServices
        .agentBuilder(CreativeWriter.class)
        .chatModel(BASE_MODEL)
        .outputName("story")
        .build();

StyledWriter styledWriter = AgenticServices
        .sequenceBuilder(StyledWriter.class)
        .subAgents(creativeWriter, styleReviewLoop)
        .outputName("story")
        .build();

String story = styledWriter.writeStoryWithStyle("용과 마법사", "코미디");
```

### 병렬 워크플로우

때로는 여러 에이전트를 병렬로 호출하는 것이 유용하며, 특히 동일한 입력에 대해 독립적으로 작업할 수 있을 때 그렇습니다. 이는 여러 에이전트가 동시에 호출되고 출력이 단일 결과로 결합되는 병렬 워크플로우 패턴을 사용하여 달성할 수 있습니다.

예를 들어, 영화와 음식 전문가를 사용하여 특정 분위기에 맞는 영화와 식사를 결합하여 사랑스러운 저녁을 위한 몇 가지 계획을 생성해 보겠습니다.

```java
public interface FoodExpert {

    @UserMessage("""
        당신은 훌륭한 저녁 계획가입니다.
        주어진 분위기에 맞는 3가지 식사 목록을 제안하세요.
        분위기는 {{mood}}입니다.
        각 식사에 대해 식사 이름만 제공하세요.
        3개 항목의 목록만 제공하고 다른 것은 포함하지 마세요.
        """)
    @Agent
    List<String> findMeal(@V("mood") String mood);
}

public interface MovieExpert {

    @UserMessage("""
        당신은 훌륭한 저녁 계획가입니다.
        주어진 분위기에 맞는 3개의 영화 목록을 제안하세요.
        분위기는 {{mood}}입니다.
        3개 항목의 목록만 제공하고 다른 것은 포함하지 마세요.
        """)
    @Agent
    List<String> findMovie(@V("mood") String mood);
}
```

두 전문가의 작업이 독립적이므로 다음과 같이 `AgenticServices.parallelBuilder()` 메서드를 사용하여 병렬로 호출할 수 있습니다:

```java
FoodExpert foodExpert = AgenticServices
        .agentBuilder(FoodExpert.class)
        .chatModel(BASE_MODEL)
        .outputName("meals")
        .build();

MovieExpert movieExpert = AgenticServices
        .agentBuilder(MovieExpert.class)
        .chatModel(BASE_MODEL)
        .outputName("movies")
        .build();

EveningPlannerAgent eveningPlannerAgent = AgenticServices
        .parallelBuilder(EveningPlannerAgent.class)
        .subAgents(foodExpert, movieExpert)
        .executor(Executors.newFixedThreadPool(2))
        .outputName("plans")
        .output(agenticScope -> {
            List<String> movies = agenticScope.readState("movies", List.of());
            List<String> meals = agenticScope.readState("meals", List.of());

            List<EveningPlan> moviesAndMeals = new ArrayList<>();
            for (int i = 0; i < movies.size(); i++) {
                if (i >= meals.size()) {
                    break;
                }
                moviesAndMeals.add(new EveningPlan(movies.get(i), meals.get(i)));
            }
            return moviesAndMeals;
        })
        .build();

List<EveningPlan> plans = eveningPlannerAgent.plan("로맨틱");
```

여기서 `EveningPlannerAgent`에 정의된 `AgenticScope`의 `output` 함수를 통해 두 하위 에이전트의 출력을 조합하여 주어진 분위기에 맞는 영화와 식사를 결합한 `EveningPlan` 객체 목록을 생성할 수 있습니다. `output` 메서드는 특히 병렬 워크플로우와 관련이 있지만, 실제로 `AgenticScope`에서 단순히 값을 반환하는 대신 하위 에이전트의 출력을 단일 결과로 결합하는 방법을 정의하기 위해 모든 워크플로우 패턴에서 사용할 수 있습니다. `executor` 메서드를 사용하면 하위 에이전트를 병렬로 실행하는 데 사용될 `Executor`를 선택적으로 제공할 수도 있으며, 그렇지 않으면 기본적으로 내부 캐시된 스레드 풀이 사용됩니다.

### 조건부 워크플로우

또 다른 일반적인 요구 사항은 특정 조건이 충족될 때만 특정 에이전트를 호출하는 것입니다. 예를 들어, 사용자 요청을 처리하기 전에 분류하여 요청의 카테고리에 따라 다른 에이전트가 처리를 수행할 수 있도록 하는 것이 유용할 수 있습니다. 이는 다음 `CategoryRouter`를 사용하여 달성할 수 있습니다

```java
public interface CategoryRouter {

    @UserMessage("""
        다음 사용자 요청을 분석하고 'legal', 'medical' 또는 'technical'로 분류하세요.
        요청이 해당 카테고리 중 어느 것에도 속하지 않는 경우 'unknown'으로 분류하세요.
        해당 단어 중 하나만 답하고 다른 것은 포함하지 마세요.
        사용자 요청은: '{{request}}'.
        """)
    @Agent("사용자 요청을 분류합니다")
    RequestCategory classify(@V("request") String request);
}
```

`RequestCategory` enum 값을 반환합니다.

```java
public enum RequestCategory {
    LEGAL, MEDICAL, TECHNICAL, UNKNOWN
}
```

이런 방식으로 다음과 같은 `MedicalExpert` 에이전트를 정의하면:

```java
public interface MedicalExpert {

    @UserMessage("""
        당신은 의료 전문가입니다.
        다음 사용자 요청을 의료 관점에서 분석하고 최상의 답변을 제공하세요.
        사용자 요청은 {{request}}입니다.
        """)
    @Agent("의료 전문가")
    String medical(@V("request") String request);
}
```
그리고 유사한 `LegalExpert`와 `TechnicalExpert` 에이전트가 있다면, `ExpertRouterAgent`를 생성할 수 있습니다

```java
public interface ExpertRouterAgent {

    @Agent
    String ask(@V("request") String request);
}
```

사용자 요청의 카테고리에 따라 적절한 에이전트를 호출하는 조건부 워크플로우를 구현합니다.

```java
CategoryRouter routerAgent = AgenticServices
        .agentBuilder(CategoryRouter.class)
        .chatModel(BASE_MODEL)
        .outputName("category")
        .build();

MedicalExpert medicalExpert = AgenticServices
        .agentBuilder(MedicalExpert.class)
        .chatModel(BASE_MODEL)
        .outputName("response")
        .build();
LegalExpert legalExpert = AgenticServices
        .agentBuilder(LegalExpert.class)
        .chatModel(BASE_MODEL)
        .outputName("response")
        .build();
TechnicalExpert technicalExpert = AgenticServices
        .agentBuilder(TechnicalExpert.class)
        .chatModel(BASE_MODEL)
        .outputName("response")
        .build();

UntypedAgent expertsAgent = AgenticServices.conditionalBuilder()
        .subAgents( agenticScope -> agenticScope.readState("category", RequestCategory.UNKNOWN) == RequestCategory.MEDICAL, medicalExpert)
        .subAgents( agenticScope -> agenticScope.readState("category", RequestCategory.UNKNOWN) == RequestCategory.LEGAL, legalExpert)
        .subAgents( agenticScope -> agenticScope.readState("category", RequestCategory.UNKNOWN) == RequestCategory.TECHNICAL, technicalExpert)
        .build();

ExpertRouterAgent expertRouterAgent = AgenticServices
        .sequenceBuilder(ExpertRouterAgent.class)
        .subAgents(routerAgent, expertsAgent)
        .outputName("response")
        .build();

String response = expertRouterAgent.ask("다리가 부러졌는데 어떻게 해야 하나요");
```

## 비동기 에이전트

기본적으로 모든 에이전트 호출은 에이전트 시스템의 루트 에이전트를 호출한 동일한 스레드에서 수행되므로 동기식입니다. 즉, 에이전트 시스템의 실행은 다음 에이전트로 진행하기 전에 각 에이전트의 완료를 기다립니다. 그러나 많은 경우에 이것은 필요하지 않으며, 에이전트를 비동기 방식으로 호출하여 해당 에이전트의 완료를 기다리지 않고 에이전트 시스템의 실행이 진행되도록 하는 것이 유용할 수 있습니다.

이러한 이유로 에이전트 빌더의 `async` 메서드를 사용하여 에이전트를 비동기로 플래그 지정할 수 있습니다. 이렇게 하면 해당 에이전트의 호출이 별도의 스레드에서 수행되고 에이전트 시스템의 실행은 해당 에이전트의 완료를 기다리지 않고 진행됩니다. 비동기 에이전트의 결과는 완료되는 즉시 `AgenticScope`에서 사용할 수 있으며, `AgenticScope`는 다른 에이전트의 후속 호출에 대한 입력으로 필요할 때만 해당 결과를 기다리며 차단됩니다.

예를 들어, 병렬 워크플로우 섹션에서 논의된 `FoodExpert`와 `MovieExpert` 에이전트는 서로 독립적이므로 비동기로 플래그를 지정하면 순차 워크플로우에서 사용되더라도 동시에 실행되도록 만들 수 있습니다.

```java
FoodExpert foodExpert = AgenticServices
        .agentBuilder(FoodExpert.class)
        .chatModel(BASE_MODEL)
        .async(true)
        .outputName("meals")
        .build();

MovieExpert movieExpert = AgenticServices
        .agentBuilder(MovieExpert.class)
        .chatModel(BASE_MODEL)
        .async(true)
        .outputName("movies")
        .build();

EveningPlannerAgent eveningPlannerAgent = AgenticServices
        .sequenceBuilder(EveningPlannerAgent.class)
        .subAgents(foodExpert, movieExpert)
        .executor(Executors.newFixedThreadPool(2))
        .outputName("plans")
        .output(agenticScope -> {
            List<String> movies = agenticScope.readState("movies", List.of());
            List<String> meals = agenticScope.readState("meals", List.of());

            List<EveningPlan> moviesAndMeals = new ArrayList<>();
            for (int i = 0; i < movies.size(); i++) {
                if (i >= meals.size()) {
                    break;
                }
                moviesAndMeals.add(new EveningPlan(movies.get(i), meals.get(i)));
            }
            return moviesAndMeals;
        })
        .build();

List<EveningPlan> plans = eveningPlannerAgent.plan("로맨틱");
```

## 오류 처리

복잡한 에이전트 시스템에서는 에이전트가 결과를 생성하지 못하거나, 외부 도구를 사용할 수 없거나, 에이전트 실행 중에 예기치 않은 오류가 발생하는 등 많은 문제가 발생할 수 있습니다.

이러한 이유로 `errorHandler` 메서드를 통해 에이전트 시스템에 다음과 같이 정의된 `ErrorContext`를 변환하는 함수인 오류 핸들러를 제공할 수 있습니다

```java
record ErrorContext(String agentName, AgenticScope agenticScope, AgentInvocationException exception) { }
```

3가지 가능성 중 하나일 수 있는 `ErrorRecoveryResult`로 변환합니다:

1. `ErrorRecoveryResult.throwException()` - 기본 동작으로 문제를 일으킨 `Exception`을 루트 호출자까지 단순히 전파합니다
2. `ErrorRecoveryResult.retry()` - 가능한 경우 몇 가지 수정 조치를 취한 후 에이전트 호출을 다시 시도합니다
3. `ErrorRecoveryResult.result(Object result)` - 문제를 무시하고 제공된 결과를 실패한 에이전트의 결과로 반환합니다.

예를 들어, 순차 워크플로우의 처음 예제에서 필요한 인자가 누락된 경우

```java
UntypedAgent novelCreator = AgenticServices
        .sequenceBuilder()
        .subAgents(creativeWriter, audienceEditor, styleEditor)
        .outputName("story")
        .build();

Map<String, Object> input = Map.of(
        // 오류를 발생시키기 위해 "topic" 항목 누락
        // "topic", "용과 마법사",
        "style", "판타지",
        "audience", "젊은 성인"
);
```

실행은 다음과 같은 예외로 실패합니다

```
dev.langchain4j.agentic.agent.MissingArgumentException: 누락된 인자: topic
```

이 문제를 해결하기 위해 이 경우 다음과 같이 agenticScope에 누락된 인자를 제공하는 적절한 `errorHandler`로 에이전트를 구성하여 이 오류를 처리하고 복구할 수 있습니다.

```java
UntypedAgent novelCreator = AgenticServices.sequenceBuilder()
        .subAgents(creativeWriter, audienceEditor, styleEditor)
        .errorHandler(errorContext -> {
            if (errorContext.agentName().equals("generateStory") &&
                    errorContext.exception() instanceof MissingArgumentException mEx && mEx.argumentName().equals("topic")) {
                errorContext.agenticScope().writeState("topic", "용과 마법사");
                errorRecoveryCalled.set(true);
                return ErrorRecoveryResult.retry();
            }
            return ErrorRecoveryResult.throwException();
        })
        .outputName("story")
        .build();
```

## 관찰 가능성

에이전트의 호출을 추적하고 로깅하는 것은 디버깅과 해당 에이전트가 참여하는 전체 에이전트 시스템의 집계 동작을 이해하는 데 매우 중요할 수 있습니다. 이러한 이유로 `langchain4j-agentic` 모듈은 에이전트 빌더의 `beforeAgentInvocation` 및 `afterAgentInvocation` 메서드를 통해 두 가지 다른 리스너를 등록할 수 있으며, 이들은 각각 에이전트 호출 직전과 작업을 완료하고 결과를 반환한 직후에 알림을 받습니다. 예를 들어 다음 `CreativeWriter` 에이전트 구성은 호출될 때와 생성한 이야기가 무엇인지 콘솔에 로그를 남깁니다.

```java
CreativeWriter creativeWriter = AgenticServices.agentBuilder(CreativeWriter.class)
    .chatModel(baseModel())
    .outputName("story")
    .beforeAgentInvocation(request -> System.out.println("CreativeWriter를 호출하는 중, 주제: " + request.inputs().get("topic")))
    .afterAgentInvocation(response -> System.out.println("CreativeWriter가 생성한 이야기: " + response.output()))
    .build();
```

이러한 리스너는 각각 `AgentRequest`와 `AgentResponse`를 인자로 받으며, 이들은 해당 호출에 사용된 `AgenticScope` 인스턴스와 함께 에이전트 호출에 대한 이름, 받은 입력 및 생성한 출력과 같은 유용한 정보를 제공합니다. 이러한 리스너는 에이전트 호출을 수행하는 데 사용되는 동일한 스레드에서 호출되므로 동기식이며 긴 차단 작업을 수행하지 않아야 합니다.

## 선언적 API

지금까지 논의한 모든 워크플로우 패턴은 선언적 API를 사용하여 정의할 수 있으며, 이를 통해 더 간결하고 읽기 쉽게 워크플로우를 정의할 수 있습니다. `langchain4j-agentic` 모듈은 에이전트와 워크플로우를 더 선언적인 스타일로 정의하는 데 사용할 수 있는 일련의 어노테이션을 제공합니다.

예를 들어 이전 섹션에서 프로그래매틱하게 정의한 병렬 워크플로우를 구현하는 `EveningPlannerAgent`는 다음과 같이 선언적 API를 사용하여 다시 작성할 수 있습니다:

```java
public interface EveningPlannerAgent {

    @ParallelAgent(outputName = "plans", subAgents = {
            @SubAgent(type = FoodExpert.class, outputName = "meals"),
            @SubAgent(type = MovieExpert.class, outputName = "movies")
    })
    List<EveningPlan> plan(@V("mood") String mood);

    @ParallelExecutor
    static Executor executor() {
        return Executors.newFixedThreadPool(2);
    }

    @Output
    static List<EveningPlan> createPlans(@V("movies") List<String> movies, @V("meals") List<String> meals) {
        List<EveningPlan> moviesAndMeals = new ArrayList<>();
        for (int i = 0; i < movies.size(); i++) {
            if (i >= meals.size()) {
                break;
            }
            moviesAndMeals.add(new EveningPlan(movies.get(i), meals.get(i)));
        }
        return moviesAndMeals;
    }
}
```

이 경우 `@Output`으로 어노테이션된 정적 메서드는 하위 에이전트의 출력을 단일 결과로 결합하는 방법을 정의하는 데 사용되며, 이는 `AgenticScope`의 함수를 `output` 메서드에 전달하는 것과 정확히 동일한 방식입니다.

이 인터페이스가 정의되면 `AgenticServices.createAgenticSystem()` 메서드를 사용하여 `EveningPlannerAgent`의 인스턴스를 생성하고 이전과 정확히 동일하게 사용할 수 있습니다.

```java
EveningPlannerAgent eveningPlannerAgent = AgenticServices
        .createAgenticSystem(EveningPlannerAgent.class, BASE_MODEL);
List<EveningPlan> plans = eveningPlannerAgent.plan("로맨틱");
```

이 경우 `AgenticServices.createAgenticSystem()` 메서드는 기본적으로 이 에이전트 시스템의 모든 하위 에이전트를 생성하는 데 사용되는 `ChatModel`도 제공받습니다. 그러나 특정 하위 에이전트에 대해 다른 `ChatModel`을 선택적으로 지정할 수도 있으며, 해당 에이전트와 함께 사용할 `ChatModel`을 반환하는 `@ChatModelSupplier`로 어노테이션된 정적 메서드를 정의에 추가하면 됩니다. 예를 들어 `FoodExpert` 에이전트는 다음과 같이 자체 `ChatModel`을 정의할 수 있습니다:

```java
public interface FoodExpert {

    @UserMessage("""
        당신은 훌륭한 저녁 계획가입니다.
        주어진 분위기에 맞는 3가지 식사 목록을 제안하세요.
        분위기는 {{mood}}입니다.
        각 식사에 대해 식사 이름만 제공하세요.
        3개 항목의 목록만 제공하고 다른 것은 포함하지 마세요.
        """)
    @Agent
    List<String> findMeal(@V("mood") String mood);

    @ChatModelSupplier
    static ChatModel chatModel() {
        return FOOD_MODEL;
    }
}
```

매우 유사한 방식으로 에이전트 인터페이스의 다른 `static` 메서드에 어노테이션을 달면 채팅 메모리, 사용할 수 있는 도구 등 에이전트의 다른 측면을 선언적으로 구성할 수 있습니다. 이러한 메서드는 다음 표에 다르게 명시되지 않는 한 인자가 없어야 합니다. 이러한 목적을 위해 사용 가능한 어노테이션 목록은 다음과 같습니다:

| 어노테이션 이름               | 설명                                                                                                                                                   |
|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `@ChatModelSupplier`          | 이 에이전트가 사용할 `ChatModel`을 반환합니다.                                                                                                             |
| `@ChatMemorySupplier`         | 이 에이전트가 사용할 `ChatMemory`를 반환합니다.                                                                                                            |
| `@ChatMemoryProviderSupplier` | 이 에이전트가 사용할 `ChatMemoryProvider`를 반환합니다.<br/>이 메서드는 생성된 메모리의 memoryId로 사용할 `Object`를 인자로 요구합니다. |
| `@ContentRetrieverSupplier`   | 이 에이전트가 사용할 `ContentRetriever`를 반환합니다.                                                                                                      |
| `@BeforeAgentInvocation`      | 에이전트 호출을 수행하기 직전에 알림을 받습니다.<br/>이 메서드는 `AgentRequest`를 인자로 요구합니다.                                           |
| `@AfterAgentInvocation`       | 에이전트 호출이 완료되면 알림을 받습니다.<br/>이 메서드는 `AgentResponse`를 인자로 요구합니다.                                                |
| `@RetrievalAugmentorSupplier` | 이 에이전트가 사용할 `RetrievalAugmentor`를 반환합니다.                                                                                                    |
| `@ToolsSupplier`              | 이 에이전트가 사용할 도구 또는 도구 세트를 반환합니다.<br/> 단일 `Object` 또는 `Object[]`를 반환할 수 있습니다                                        |
| `@ToolProviderSupplier`       | 이 에이전트가 사용할 `ToolProvider`를 반환합니다.                                                                                                          |

이 선언적 API의 또 다른 예를 들기 위해, 조건부 워크플로우 섹션에서 시연된 `ExpertsAgent`를 이를 통해 다시 정의해 보겠습니다.

```java
public interface ExpertsAgent {

    @ConditionalAgent(outputName = "response", subAgents = {
            @SubAgent(type = MedicalExpert.class, outputName = "response"),
            @SubAgent(type = TechnicalExpert.class, outputName = "response"),
            @SubAgent(type = LegalExpert.class, outputName = "response")
    })
    String askExpert(@V("request") String request);

    @ActivationCondition(MedicalExpert.class)
    static boolean activateMedical(@V("category") RequestCategory category) {
        return category == RequestCategory.MEDICAL;
    }

    @ActivationCondition(TechnicalExpert.class)
    static boolean activateTechnical(@V("category") RequestCategory category) {
        return category == RequestCategory.TECHNICAL;
    }

    @ActivationCondition(LegalExpert.class)
    static boolean activateLegal(@V("category") RequestCategory category) {
        return category == RequestCategory.LEGAL;
    }
}
```

이 경우 `@ActivationCondition` 어노테이션의 값은 해당 어노테이션이 달린 메서드가 `true`를 반환할 때 활성화되는 에이전트 클래스 세트를 참조합니다.

## 메모리 및 컨텍스트 엔지니어링

지금까지 논의한 모든 에이전트는 상태가 없으므로 이전 상호작용의 컨텍스트나 메모리를 유지하지 않습니다. 그러나 다른 AI 서비스와 마찬가지로 에이전트에 `ChatMemory`를 제공하여 여러 호출에 걸쳐 컨텍스트를 유지할 수 있습니다.

앞서 말한 `MedicalExpert`에 메모리를 제공하려면 해당 서명에 `@MemoryId`로 어노테이션된 필드를 추가하기만 하면 됩니다.

```java
public interface MedicalExpertWithMemory {

    @UserMessage("""
        당신은 의료 전문가입니다.
        다음 사용자 요청을 의료 관점에서 분석하고 최상의 답변을 제공하세요.
        사용자 요청은 {{request}}입니다.
        """)
    @Agent("의료 전문가")
    String medical(@MemoryId String memoryId, @V("request") String request);
}
```

그리고 에이전트를 빌드할 때 메모리 제공자를 설정합니다:

```java
MedicalExpertWithMemory medicalExpert = AgenticServices
        .agentBuilder(MedicalExpertWithMemory.class)
        .chatModel(BASE_MODEL)
        .chatMemoryProvider(memoryId -> MessageWindowChatMemory.withMaxMessages(10))
        .outputName("response")
        .build();
```

일반적으로 이것은 독립적으로 사용되는 단일 에이전트에는 충분하지만, 에이전트 시스템에 참여하는 에이전트에는 제한적일 수 있습니다. 기술 및 법률 전문가도 메모리를 제공받고 `ExpertRouterAgent`도 메모리를 갖도록 재정의되었다고 가정해 보겠습니다:

```java
public interface ExpertRouterAgentWithMemory {

    @Agent
    String ask(@MemoryId String memoryId, @V("request") String request);
}
```

이 에이전트에 대한 다음 두 호출의 시퀀스

```java
String response1 = expertRouterAgent.ask("1", "다리가 부러졌는데, 어떻게 해야 하나요?");

String legalResponse1 = expertRouterAgent.ask("1", "이 손해를 일으킨 이웃을 고소해야 하나요?");
```

두 번째 질문이 법률 전문가에게 라우팅되고, 법률 전문가는 처음 호출되어 이전 질문에 대한 메모리가 없기 때문에 예상한 결과를 제공하지 못합니다.

이 문제를 해결하려면 법률 전문가에게 호출 이전에 발생한 컨텍스트와 내용을 제공해야 하며, 이는 `AgenticScope`에 자동으로 저장된 정보가 도움이 될 수 있는 또 다른 사용 사례입니다.

특히 `AgenticScope`는 모든 에이전트의 호출 시퀀스를 추적하고 해당 호출을 단일 대화로 연결하여 컨텍스트를 생성할 수 있습니다. 이 컨텍스트는 그대로 사용하거나 필요한 경우 더 짧은 버전으로 요약할 수 있으며, 예를 들어 `ContextSummarizer` 에이전트를 정의할 수 있습니다.

```java
public interface ContextSummarizer {

    @UserMessage("""
        AI 에이전트와 사용자 간의 다음 대화를
        최대 2문장으로 매우 짧게 요약하세요.

        사용자 대화는: '{{it}}'.
        """)
    String summarize(String conversation);
}
```

이 에이전트를 사용하여 법률 전문가를 재정의하고 이전 대화의 컨텍스트 요약을 제공하여 새로운 질문에 답변할 때 이전 상호작용을 고려할 수 있도록 할 수 있습니다.

```java
LegalExpertWithMemory legalExpert = AgenticServices
        .agentBuilder(LegalExpertWithMemory.class)
        .chatModel(BASE_MODEL)
        .chatMemoryProvider(memoryId -> MessageWindowChatMemory.withMaxMessages(10))
        .context(agenticScope -> contextSummarizer.summarize(agenticScope.contextAsConversation()))
        .outputName("response")
        .build();
```

더 일반적으로 에이전트에 제공되는 컨텍스트는 `AgenticScope` 상태의 모든 함수가 될 수 있습니다. 이러한 설정을 통해 법률 전문가는 이웃이 야기한 손해에 대해 고소해야 하는지 물었을 때 의료 전문가와의 이전 대화를 고려하여 더 정보에 기반한 답변을 제공할 수 있습니다.

내부적으로 에이전트 프레임워크는 법률 전문가에게 전송된 사용자 메시지를 자동으로 다시 작성하여 추가 컨텍스트를 제공하므로 이전 대화의 요약된 컨텍스트가 포함되며, 이 경우 실제 사용자 메시지는 다음과 같습니다:

```
"이 컨텍스트를 고려하면 \"사용자가 다리가 부러진 후 무엇을 해야 하는지 물었고, AI는 다리를 고정하고 얼음을 대고 의료 진료를 받는 것과 같은 즉각적인 조치에 대한 의료 조언을 제공했습니다.\"
당신은 법률 전문가입니다.
다음 사용자 요청을 법률 관점에서 분석하고 최상의 답변을 제공하세요.
사용자 요청은 이 손해를 일으킨 이웃을 고소해야 하나요?입니다."
```

여기서 에이전트에 대한 가능한 컨텍스트 생성의 예로 논의된 요약된 컨텍스트는 일반적으로 유용하므로 다음과 같이 `summarizedContext` 메서드를 사용하여 더 편리한 방식으로 에이전트에 정의할 수 있습니다:

```java
LegalExpertWithMemory legalExpert = AgenticServices
        .agentBuilder(LegalExpertWithMemory.class)
        .chatModel(BASE_MODEL)
        .chatMemoryProvider(memoryId -> MessageWindowChatMemory.withMaxMessages(10))
        .summarizedContext("medical", "technical")
        .outputName("response")
        .build();
```

이렇게 하면 내부적으로 앞서 논의한 `ContextSummarizer` 에이전트를 사용하여 정의된 에이전트와 동일한 채팅 모델로 실행합니다. 또한 이 메서드에 컨텍스트를 요약해야 하는 에이전트의 이름들을 가변 인자로 추가할 수 있으므로 해당 에이전트에 대해서만 요약이 수행되고 에이전트 시스템에서 사용되는 모든 에이전트에 대해서는 수행되지 않습니다.

### AgenticScope 레지스트리 및 지속성

`AgenticScope`는 에이전트 시스템 실행 중에 생성되고 사용되는 일시적인 데이터 구조입니다. 에이전트 시스템당 사용자당 하나의 `AgenticScope`가 있습니다. 메모리가 사용되지 않는 무상태 실행의 경우, `AgenticScope`는 실행이 끝나면 자동으로 폐기되고 해당 상태는 어디에도 저장되지 않습니다. 

반대로, 에이전트 시스템이 메모리를 사용할 때 `AgenticScope`는 내부 레지스트리에 저장됩니다. 이 경우 `AgenticScope`는 사용자가 상태를 유지하고 대화식으로 에이전트 시스템과 상호작용할 수 있도록 레지스트리에 영구적으로 남아 있습니다. 이러한 이유로 특정 ID를 가진 `AgenticScope`가 더 이상 필요하지 않을 때 레지스트리에서 명시적으로 제거해야 합니다. 이를 위해 에이전트 시스템의 루트 에이전트는 `AgenticScopeAccess` 인터페이스를 구현해야 하므로 레지스트리에서 제거해야 하는 `AgenticScope`의 ID를 전달하여 `evictAgenticScope` 메서드를 호출할 수 있습니다:

```java
agent.evictAgenticScope(memoryId);
```

`AgenticScope`와 해당 레지스트리는 모두 순수하게 메모리 내 데이터 구조입니다. 이것은 단순한 에이전트 시스템에는 대게 충분하지만, 경우에 따라 데이터베이스나 파일 시스템과 같은 더 내구성 있는 저장소에 `AgenticScope` 상태를 지속시키는 것이 유용할 수 있습니다. 이를 달성하기 위해 `langchain4j-agentic` 모듈은 `AgenticScopeStore` 인터페이스의 구현인 사용자 정의 지속성 계층을 플러그인할 수 있는 SPI를 제공합니다. 이 지속성 계층을 프로그래맨틱하게 설정할 수 있습니다:

```java
AgenticScopePersister.setStore(new MyAgenticScopeStore());
```

또는 표준 Java Service Provider 인터페이스를 사용하여 `META-INF/services/dev.langchain4j.agentic.scope.AgenticScopeStore`라는 파일을 생성하고 `AgenticScopeStore` 인터페이스를 구현하는 클래스의 완전한 이름을 포함시킵니다.

## 순수 에이전틱 AI

지금까지 모든 에이전트는 결정론적 워크플로우를 사용하여 에이전틱 시스템을 생성하기 위해 연결되고 결합되었습니다. 그러나 에이전틱 시스템이 더 유연하고 적응적이어야 하는 경우가 있으며, 에이전트가 컨텍스트와 이전 상호작용의 결과를 기반으로 진행 방법을 결정할 수 있도록 해야 합니다. 이를 종종 "순수 에이전틱 AI"라고 합니다.

이를 위해 `langchain4j-agentic` 모듈은 하위 에이전트 세트를 제공할 수 있고 자율적으로 계획을 생성하여 다음에 호출할 에이전트를 결정하거나 할당된 작업이 완료되었는지 판단할 수 있는 수퍼바이저 에이전트를 즉시 사용 가능한 형태로 제공합니다.

이것이 어떻게 작동하는지 예시를 제공하기 위해 은행 계좌에서 돈을 입금하거나 출금하거나 주어진 금액을 한 통화에서 다른 통화로 환전할 수 있는 몇 가지 에이전트를 정의해 보겠습니다.

```java
public interface WithdrawAgent {

    @SystemMessage("""
            당신은 사용자 계좌에서 미국 달러(USD)만 출금할 수 있는 은행원입니다.
            """)
    @UserMessage("""
            {{user}}의 계좌에서 {{amount}} USD를 출금하고 새 잔액을 반환하세요.
            """)
    @Agent("계좌에서 USD를 출금하는 은행원")
    String withdraw(@V("user") String user, @V("amount") Double amount);
}

public interface CreditAgent {
    @SystemMessage("""
        당신은 사용자 계좌에 미국 달러(USD)만 입금할 수 있는 은행원입니다.
        """)
    @UserMessage("""
        {{user}}의 계좌에 {{amount}} USD를 입금하고 새 잔액을 반환하세요.
        """)
    @Agent("계좌에 USD를 입금하는 은행원")
    String credit(@V("user") String user, @V("amount") Double amount);
}

public interface ExchangeAgent {
    @UserMessage("""
            당신은 다른 통화로 돈을 교환하는 환전 담당자입니다.
            도구를 사용하여 {{amount}} {{originalCurrency}}를 {{targetCurrency}}로 환전하고
            도구가 제공한 최종 금액만 그대로 반환하고 다른 것은 포함하지 마세요.
            """)
    @Agent("주어진 금액을 원래 통화에서 목표 통화로 변환하는 환전사")
    Double exchange(@V("originalCurrency") String originalCurrency, @V("amount") Double amount, @V("targetCurrency") String targetCurrency);
}
```

이러한 모든 에이전트는 작업을 수행하기 위해 외부 도구를 사용하며, 특히 사용자 계좌에서 돈을 출금하거나 입금하는 데 사용할 수 있는 `BankTool`을 사용합니다

```java
public class BankTool {

    private final Map<String, Double> accounts = new HashMap<>();

    void createAccount(String user, Double initialBalance) {
        if (accounts.containsKey(user)) {
            throw new RuntimeException("사용자 " + user + "의 계좌가 이미 존재합니다");
        }
        accounts.put(user, initialBalance);
    }

    double getBalance(String user) {
        Double balance = accounts.get(user);
        if (balance == null) {
            throw new RuntimeException("사용자 " + user + "의 잔액을 찾을 수 없습니다");
        }
        return balance;
    }

    @Tool("주어진 사용자에게 주어진 금액을 입금하고 새 잔액을 반환합니다")
    Double credit(@P("사용자 이름") String user, @P("금액") Double amount) {
        Double balance = accounts.get(user);
        if (balance == null) {
            throw new RuntimeException("사용자 " + user + "의 잔액을 찾을 수 없습니다");
        }
        Double newBalance = balance + amount;
        accounts.put(user, newBalance);
        return newBalance;
    }

    @Tool("주어진 사용자에게서 주어진 금액을 출금하고 새 잔액을 반환합니다")
    Double withdraw(@P("사용자 이름") String user, @P("금액") Double amount) {
        Double balance = accounts.get(user);
        if (balance == null) {
            throw new RuntimeException("사용자 " + user + "의 잔액을 찾을 수 없습니다");
        }
        Double newBalance = balance - amount;
        accounts.put(user, newBalance);
        return newBalance;
    }
}
```

그리고 아마도 최신 환율을 제공하는 REST 서비스를 사용하여 한 통화에서 다른 통화로 돈을 환전하는 데 사용할 수 있는 `ExchangeTool`이 있습니다.

```java
public class ExchangeTool {

    @Tool("주어진 금액을 원래 통화에서 목표 통화로 환전합니다")
    Double exchange(@P("원래 통화") String originalCurrency, @P("금액") Double amount, @P("목표 통화") String targetCurrency) {
        // 환율을 가져오기 위해 REST 서비스를 호출합니다
    }
}
```

이제 평소와 같이 `AgenticServices.agentBuilder()` 메서드를 사용하여 이러한 에이전트의 인스턴스를 생성하고, 이러한 도구를 사용하도록 구성한 다음, 수퍼바이저 에이전트의 하위 에이전트로 사용할 수 있습니다.

```java
BankTool bankTool = new BankTool();
bankTool.createAccount("Mario", 1000.0);
bankTool.createAccount("Georgios", 1000.0);

WithdrawAgent withdrawAgent = AgenticServices
        .agentBuilder(WithdrawAgent.class)
        .chatModel(BASE_MODEL)
        .tools(bankTool)
        .build();
CreditAgent creditAgent = AgenticServices
        .agentBuilder(CreditAgent.class)
        .chatModel(BASE_MODEL)
        .tools(bankTool)
        .build();

ExchangeAgent exchange = AgenticServices
        .agentBuilder(ExchangeAgent.class)
        .chatModel(BASE_MODEL)
        .tools(new ExchangeTool())
        .build();

SupervisorAgent bankSupervisor = AgenticServices
        .supervisorBuilder()
        .chatModel(PLANNER_MODEL)
        .subAgents(withdrawAgent, creditAgent, exchangeAgent)
        .responseStrategy(SupervisorResponseStrategy.SUMMARY)
        .build();
```

하위 에이전트는 워크플로우를 구현하는 복잡한 에이전트일 수도 있으며, 수퍼바이저에게는 단일 에이전트로 보인다는 점에 유의하세요.

결과적으로 생성된 `SupervisorAgent`는 일반적으로 사용자 요청을 입력으로 받아 응답을 생성하므로, 그 시그니처는 단순히 다음과 같습니다:

```java
public interface SupervisorAgent {
    @Agent
    String invoke(@V("request") String request);
}
```

이제 다음 요청으로 이 에이전트를 호출한다고 가정해 보겠습니다:

```java
bankSupervisor.invoke("Mario의 계좌에서 Georgios의 계좌로 100 EUR를 송금하세요")
```

내부적으로 일어나는 일은 수퍼바이저 에이전트가 요청을 분석하고 `AgentInvocation` 시퀀스로 구성된 작업을 수행할 계획을 생성하는 것입니다

```java
public record AgentInvocation(String agentName, Map<String, String> arguments) {}
```

예를 들어, 위의 요청에 대해 수퍼바이저는 다음과 같은 호출 시퀀스를 생성할 수 있습니다:

```
AgentInvocation{agentName='exchange', arguments={originalCurrency=EUR, amount=100, targetCurrency=USD}}

AgentInvocation{agentName='withdraw', arguments={user=Mario, amount=115.0}}

AgentInvocation{agentName='credit', arguments={user=Georgios, amount=115.0}}

AgentInvocation{agentName='done', arguments={response=Mario의 계좌에서 Georgios의 계좌로 100 EUR의 송금이 완료되었습니다. Mario의 잔액은 885.0 USD이고, Georgios의 잔액은 1115.0 USD입니다. 환율은 EUR에서 USD로 1.15였습니다.}}
```

마지막 호출은 수퍼바이저가 작업이 완료되었다고 판단하고 수행된 모든 작업의 요약을 응답으로 반환한다는 신호를 보내는 특별한 호출입니다.

이 경우처럼 많은 경우 이 요약이 사용자에게 반환되어야 할 최종 응답이지만, 항상 그런 것은 아닙니다. 처음 예제처럼 이야기를 생성하고 주어진 스타일과 청중에 맞게 편집하기 위해 일반 시퀀스 워크플로우 대신 `SupervisorAgent`를 사용한다고 가정해 보세요. 이 경우 사용자는 최종 이야기에만 관심이 있고, 이를 생성하기 위해 수행된 중간 단계의 요약에는 관심이 없을 것입니다.

요약 대신 마지막으로 호출된 에이전트가 생성한 응답을 반환하는 것이 실제로 가장 일반적인 시나리오이므로 이것이 수퍼바이저 에이전트의 기본 동작이기도 합니다. 그러나 이 상황에서는 수행된 모든 트랜잭션의 요약을 반환하는 것이 더 적절하므로, `SupervisorAgent`가 해당 `responseStrategy` 메서드를 통해 그에 따라 구성되었습니다.

다음 섹션에서는 이것과 수퍼바이저 에이전트의 다른 가능한 사용자 지정 방법에 대해 논의합니다.

### 수퍼바이저 설계 및 사용자 지정

더 일반적으로, 수퍼바이저가 생성한 요약과 마지막으로 호출된 에이전트의 마지막 응답 중 어떤 것이 반환하기에 가장 적절한지 미리 알 수 없는 경우가 있을 수 있습니다. 이러한 상황을 위해 원본 사용자 요청과 함께 두 가지 가능한 응답을 전달받고, 어떤 것이 요청에 더 잘 맞는지 결정하기 위해 점수를 매기고 어떤 것을 반환할지 결정하는 두 번째 에이전트가 사용 가능하게 되었습니다. 

`SupervisorResponseStrategy` 열거형은 이 점수 매기기 에이전트를 활성화하거나 점수 매기기 프로세스를 건너뛰고 항상 두 응답 중 하나를 반환할 수 있게 합니다.

```java
public enum SupervisorResponseStrategy {
    SCORED, SUMMARY, LAST
}
```

앞서 언급한 바와 같이 기본 동작은 `LAST`이며 다른 전략 구현은 `responseStrategy` 메서드를 사용하여 수퍼바이저 에이전트에 구성할 수 있습니다.

```java
AgenticServices.supervisorBuilder()
        .responseStrategy(SupervisorResponseStrategy.SCORED)
        .build();
```

예를 들어 은행 예제에서 `SCORED` 전략을 사용하면 다음과 같은 응답 점수를 생성할 수 있습니다:

```
ResponseScore{finalResponse=0.3, summary=1.0}
```

따라서 수퍼바이저 에이전트가 사용자 요청에 대한 최종 응답으로 요약을 반환하도록 합니다.

지금까지 설명한 수퍼바이저 에이전트의 아키텍처는 다음 다이어그램에 표시되어 있습니다:

![](/img/supervisor.png)

수퍼바이저가 다음 작업을 결정하기 위해 사용하는 정보는 또 다른 핵심 측면입니다. 기본적으로 수퍼바이저는 단순히 로컬 채팅 메모리를 사용하지만, 경우에 따라서는 컨텍스트 엔지니어링 섹션에서 논의한 것과 매우 유사한 방식으로 하위 에이전트의 대화를 요약하여 생성된 더 포괄적인 컨텍스트를 제공하거나 두 접근 방식을 동시에 결합하는 것이 유용할 수 있습니다. 3가지 가능성은 다음 열거형으로 표현됩니다:

```java
public enum SupervisorContextStrategy {
    CHAT_MEMORY, SUMMARIZATION, CHAT_MEMORY_AND_SUMMARIZATION
}
```

이는 `contextGenerationStrategy` 메서드를 사용하여 수퍼바이저 에이전트를 빌드할 때 설정할 수 있습니다:

```java
AgenticServices.supervisorBuilder()
        .contextGenerationStrategy(SupervisorContextStrategy.SUMMARIZATION)
        .build();
```

수퍼바이저 에이전트의 다른 사용자 지정 포인트는 결국 향후에 구현되고 사용 가능하게 될 수 있습니다.

### 수퍼바이저에 컨텍스트 제공하기

많은 실제 시나리오에서 수퍼바이저는 선택적 컨텍스트의 이점을 얻습니다: 계획을 안내해야 하는 제약 사항, 정책 또는 기본 설정(예: "내부 도구 선호", "외부 서비스 호출 금지", "통화는 USD여야 함" 등).

이 컨텍스트는 `AgenticScope`의 `supervisorContext`라는 변수에 저장됩니다. 두 가지 방법으로 제공할 수 있습니다:

- 빌드 시간 구성:

```java
SupervisorAgent bankSupervisor = AgenticServices
        .supervisorBuilder()
        .chatModel(PLANNER_MODEL)
        .supervisorContext("정책: 내부 도구 선호; 통화 USD; 외부 API 사용 금지")
        .subAgents(withdrawAgent, creditAgent, exchangeAgent)
        .responseStrategy(SupervisorResponseStrategy.SUMMARY)
        .build();
```

- 호출(타입이 지정된 수퍼바이저): `@V("supervisorContext")`로 주석이 달린 매개변수 추가:

```java
public interface SupervisorAgent {
    @Agent
    String invoke(@V("request") String request, @V("supervisorContext") String supervisorContext);
}

// 예제 호출 (이 호출에 대해 빌드 시간 값을 재정의합니다)
bankSupervisor.invoke(
        "Mario의 계좌에서 Georgios의 계좌로 100 EUR를 송금하세요",
        "정책: 먼저 USD로 변환; 은행 도구만 사용; 외부 API 사용 금지"
);
```

- 호출(타입이 지정되지 않은 수퍼바이저): 입력 맵에 `supervisorContext` 설정:

```java
Map<String, Object> input = Map.of(
        "request", "Mario의 계좌에서 Georgios의 계좌로 100 EUR를 송금하세요",
        "supervisorContext", "정책: 먼저 USD로 변환; 은행 도구만 사용; 외부 API 사용 금지"
);

String result = (String) bankSupervisor.invoke(input);
```

둘 다 제공되면 호출 값이 빌드 시간 `supervisorContext`를 재정의합니다.

## 비-AI 에이전트

지금까지 논의한 모든 에이전트는 AI 에이전트로, LLM에 기반하고 자연어 이해 및 생성이 필요한 작업을 수행하기 위해 호출될 수 있다는 의미입니다. 그러나 `langchain4j-agentic` 모듈은 REST API 호출이나 명령 실행과 같이 자연어 처리가 필요하지 않은 작업을 수행하는 데 사용할 수 있는 비-AI 에이전트도 지원합니다. 이러한 비-AI 에이전트는 실제로 도구와 더 유사하지만, 이 컨텍스트에서는 AI 에이전트와 동일한 방식으로 사용할 수 있고 더 강력하고 완전한 에이전틱 시스템을 구성하기 위해 함께 혼합할 수 있도록 에이전트로 모델링하는 것이 편리합니다.

예를 들어 수퍼바이저 예제에서 사용된 `ExchangeAgent`는 아마도 AI 에이전트로 부적절하게 모델링되었으며, 단순히 REST API를 호출하여 통화 교환을 수행하는 비-AI 에이전트로 더 잘 정의할 수 있습니다. 

```java
public class ExchangeOperator {

    @Agent(value = "주어진 금액을 원래 통화에서 목표 통화로 변환하는 환전사",
            outputName = "exchange")
    public Double exchange(@V("원래통화") String originalCurrency, @V("금액") Double amount, @V("목표통화") String targetCurrency) {
        // 통화 교환을 수행하기 위해 REST API를 호출합니다
    }
}
```

이로써 수퍼바이저에 제공된 다른 하위 에이전트와 동일한 방식으로 사용할 수 있습니다. 

```java
WithdrawAgent withdrawAgent = AgenticServices
        .agentBuilder(WithdrawAgent.class)
        .chatModel(BASE_MODEL)
        .tools(bankTool)
        .build();
CreditAgent creditAgent = AgenticServices
        .agentBuilder(CreditAgent.class)
        .chatModel(BASE_MODEL)
        .tools(bankTool)
        .build();

SupervisorAgent bankSupervisor = AgenticServices
        .supervisorBuilder()
        .chatModel(PLANNER_MODEL)
        .subAgents(withdrawAgent, creditAgent, new ExchangeOperator())
        .build();
```

본질적으로 `langchain4j-agentic`의 에이전트는 `@Agent` 주석이 달린 하나의 메서드만 있는 모든 Java 클래스가 될 수 있습니다.

마지막으로, 비-AI 에이전트는 `AgenticScope`의 상태를 읽거나 작은 작업을 실행하는 데도 유용할 수 있으며, 이러한 이유로 `AgenticServices`는 `Consumer<AgenticServices>`에서 간단한 에이전트를 생성하기 위한 `agentAction` 팩토리 메서드를 제공합니다. 예를 들어 `String` 값으로 `score`를 생성하는 `scorer` 에이전트가 있고, 해당 `score`를 `double`로 소비해야 하는 후속 `reviewer` 에이전트가 있다고 가정해 보세요. 이 경우 두 에이전트는 호환되지 않지만, `agentAction`을 사용하여 첫 번째의 출력을 두 번째에서 필요한 형식으로 적응시키고, 다음과 같이 `AgenticScope`의 `score` 상태를 다시 작성할 수 있습니다:

```java
UntypedAgent editor = AgenticServices.sequenceBuilder()
        .subAgents(
                scorer,
                AgenticServices.agentAction(agenticScope -> agenticScope.writeState("score", Double.parseDouble(agenticScope.readState("score", "0.0")))),
                reviewer)
        .build();
```

### 휴먼-인-더-루프

에이전틱 시스템을 구축할 때의 또 다른 일반적인 필요 사항은 루프에 사람을 포함시켜 시스템이 누락된 정보에 대해 사용자의 입력을 요청하거나 특정 작업을 진행하기 전에 승인을 받을 수 있도록 하는 것입니다. 이 휴먼-인-더-루프 기능은 특별한 비-AI 에이전트로 볼 수 있으며 따라서 그렇게 구현될 수 있습니다.

```java
public record HumanInTheLoop(Consumer<String> requestWriter, Supplier<String> responseReader) {

    @Agent("누락된 정보를 사용자에게 요청하는 에이전트")
    public String askUser(String request) {
        requestWriter.accept(request);
        return responseReader.get();
    }
}
```

이 다소 단순하지만 매우 일반적인 구현은 사용자에게 전달하도록 의도된 AI 요청의 `Consumer`와 결국 차단 방식으로 대기하는 사용자가 제공한 응답의 `Supplier`라는 두 함수의 사용을 기반으로 합니다.

`langchain4j-agentic` 모듈에서 즉시 제공하는 `HumanInTheLoop` 에이전트를 사용하면 에이전트 설명, 사용자에 대한 요청을 생성하는 데 입력으로 사용되는 `AgenticScope`의 상태 변수, 사용자의 응답이 기록될 출력 변수와 함께 이 두 함수를 정의할 수 있습니다.

예를 들어, 다음과 같이 `AstrologyAgent`를 정의한 경우:

```java
public interface AstrologyAgent {
    @SystemMessage("""
        당신은 사용자의 이름과 별자리를 기반으로 운세를 생성하는 점성술사입니다.
        """)
    @UserMessage("""
        {{sign}}자리인 {{name}}의 운세를 생성하세요.
        """)
    @Agent("사용자의 이름과 별자리를 기반으로 운세를 생성하는 점성술사")
    String horoscope(@V("이름") String name, @V("별자리") String sign);
}
```

이 AI 에이전트와 `HumanInTheLoop` 에이전트를 모두 사용하여 운세를 생성하기 전에 사용자에게 별자리를 물어보고, 콘솔 표준 출력으로 질문을 보내고 표준 입력에서 사용자의 응답을 읽는 `SupervisorAgent`를 만들 수 있습니다:

```java
AstrologyAgent astrologyAgent = AgenticServices
        .agentBuilder(AstrologyAgent.class)
        .chatModel(BASE_MODEL)
        .build();

HumanInTheLoop humanInTheLoop = AgenticServices
        .humanInTheLoopBuilder()
        .description("사용자의 별자리를 묻는 에이전트")
        .outputName("별자리")
        .requestWriter(request -> {
            System.out.println(request);
            System.out.print("> ");
        })
        .responseReader(() -> System.console().readLine())
        .build();

SupervisorAgent horoscopeAgent = AgenticServices
        .supervisorBuilder()
        .chatModel(PLANNER_MODEL)
        .subAgents(astrologyAgent, humanInTheLoop)
        .build();
```

이런 방식으로 사용자가 다음과 같은 요청으로 `horoscopeAgent`를 호출하면

```java
horoscopeAgent.invoke("제 이름은 Mario입니다. 제 운세는 무엇인가요?")
```

수퍼바이저 에이전트는 사용자의 별자리가 누락되어 있다는 것을 확인하고 `HumanInTheLoop` 에이전트를 호출하여 사용자에게 물어볼 것이며, 다음과 같은 출력을 생성합니다:

```
당신의 별자리는 무엇인가요?
> 
```

사용자가 답변을 제공할 때까지 기다리며, 그 후 `AstrologyAgent`를 호출하여 운세를 생성하는 데 사용됩니다.

사용자가 답변을 제공하는 데 시간이 걸릴 수 있으므로 `HumanInTheLoop` 에이전트를 비동기 에이전트로 구성하는 것이 가능하고 실제로 권장됩니다. 이렇게 하면 에이전틱 시스템이 사용자가 답변을 제공할 때까지 기다리는 동안 사용자의 입력이 필요하지 않은 에이전트들이 실행을 계속할 수 있습니다. 그러나 수퍼바이저는 다음 작업 계획이 `AgenticScope`의 전체 상태를 고려할 수 있도록 항상 모든 에이전트에 대해 차단 실행을 강제한다는 점에 유의하세요. 이러한 이유로 위 예제에서는 `HumanInTheLoop` 에이전트를 비동기 모드로 구성해도 효과가 없습니다.

## A2A 통합

추가 `langchain4j-agentic-a2a` 모듈은 [A2A](https://a2aprotocol.ai/) 프로토콜과의 원활한 통합을 제공하여 원격 A2A 서버 에이전트를 사용할 수 있고 결국 로컬로 정의된 다른 에이전트와 혼합할 수 있는 에이전틱 시스템을 구축할 수 있게 해줍니다.

예를 들어 첫 번째 예제에서 사용된 `CreativeWriter` 에이전트가 원격 A2A 서버에 정의되어 있다면, 로컬 에이전트와 동일한 방식으로 사용할 수 있지만 원격 에이전트를 호출하는 `A2ACreativeWriter` 에이전트를 만들 수 있습니다.

```java
UntypedAgent creativeWriter = AgenticServices
        .a2aBuilder(A2A_SERVER_URL)
        .inputNames("topic")
        .outputName("story")
        .build();
```

The description of the agent capabilities is automatically retrieved from the agent card provided by the A2A server. This card however doesn't provide a name for the input arguments, so it is necessary to specify them explicitly using the `inputNames` method.

Alternatively, it is possible to define a local interface for the A2A agent like:

```java
public interface A2ACreativeWriter {

    @Agent
    String generateStory(@V("주제") String topic);
}
```

so that it can be used in a more type-safe way, and the input names are automatically derived from method arguments.

```java
A2ACreativeWriter creativeWriter = AgenticServices
        .a2aBuilder(A2A_SERVER_URL, A2ACreativeWriter.class)
        .outputName("이야기")
        .build();
```

This agent can then be used in the same way as a local agent, and mixed with them, when defining a workflow or using it as a subagent for a supervisor.

The remote A2A agent must return a [Task](https://a2a-protocol.org/latest/specification/#61-task-object) type.
