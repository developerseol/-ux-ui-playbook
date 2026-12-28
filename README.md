# UX/UI Playbook KO

한국어 웹·모바일 화면의 설계, 구현, 리팩토링과 검증을 지원합니다. 프로젝트 지침에서 필요한 화면 규칙과 실습 자료로 바로 연결합니다.

[설치와 작업 프롬프트](PROMPTS.md) · [판단 기준과 근거](skills/ux-playbook/decisions.md) · [화면 예시 4개](skills/ux-playbook/assets/) · [통합 지침](skills/ux-playbook/SKILL.md)

## 디자인을 처음 배운다면

[guide.html](guide.html)을 내려받아 Safari나 Chrome에서 여세요. GitHub 코드 화면에서는 실습이 작동하지 않습니다. 설치나 로그인 없이 한 파일로 배울 수 있습니다.

1. **첫인상**에서 ‘개선 전 보기’를 누르고 남은 예산과 다음에 누를 버튼을 찾아봅니다.
2. **선택창**에서 예산을 바꿔 보고 취소합니다. 모바일과 웹을 전환해 바텀시트와 중앙 모달의 위치를 비교합니다.
3. **목록 → 필터 → 입력 → 로딩 → 되돌리기 → AI 제안** 순서로 실습합니다. 각 수업의 확인 문제로 복습합니다.
4. **용어 사전**에서 64개 용어의 화면 예시를 찾거나 차트와 표를 조작해 봅니다. 수업의 요청문을 복사해 본인 서비스의 대상과 숫자로 바꿉니다.

이 여행 앱은 학습용 예시입니다. 실제 고객 데이터, 결제, AI 호출을 사용하지 않습니다. 답안 기록은 페이지를 새로 열면 초기화됩니다.

## 1. 프로젝트에 한 번 설치하기

대상 프로젝트 폴더를 열고 파일·터미널을 사용할 수 있는 AI에게 아래 블록을 그대로 전달하세요. 빈 폴더에서도 됩니다. Git과 Python 3.9 이상이 필요합니다.

~~~text
현재 열린 프로젝트 루트를 확인하고 UX/UI 툴킷을 이 프로젝트에만 설치해 줘. 새 프로젝트면 현재 빈 폴더를 써. 기존 작업과 지침 파일, 심볼릭 링크, 하위 폴더별 규칙을 먼저 확인해.
프로젝트 밖의 새 임시 폴더에 git clone --depth 1 https://github.com/developerseol/-ux-ui-playbook.git ux-playbook-source 로 받아 줘. 출처와 커밋을 확인하고 README.md, install.py, instructions.md, 적용할 스킬을 검토해.
받은 폴더에서 python3 install.py --target "대상 프로젝트 절대경로" --tool both --instructions --update-known --check 를 실제 경로로 실행해. 계획에 포함된 파일과 지침 경로를 확인해. 충돌이 없으면 --check만 빼고 실행해. AGENTS.md와 CLAUDE.md에 instructions.md의 UI 전용 블록을 프로젝트별 경로로 연결해. 기존 우선 지침이 있으면 설치기가 선택한 경로를 쓰고 원문과 기존 연결을 보존해. 별도로 중복 추가하지 마. 수정된 파일, 모호한 루트, 기존 정책 충돌은 임의로 덮지 말고 차이와 해결안을 알려 줘.
같은 --check에서 Pending 0을 확인하고 실제 지침 블록과 참조 경로, 도구별 스킬 7개, 예시 PNG 4개, docs/ux-playbook/guide.html을 확인해. 이번 세션에서도 설치한 ux-playbook/SKILL.md와 decisions.md, principles.md를 직접 읽어 적용할 규칙과 확인하지 못한 부분을 알려 줘. 제품 코드, 전역 설정 변경과 커밋은 하지 마.
~~~

### 설치와 함께 첫 작업까지 요청하려면

위 설치 요청 끝에 아래 중 한 문장만 덧붙이세요. 대괄호는 내 과업으로 바꿉니다. 구현은 별도로 요청할 때 시작합니다.

- **신규** — 설치 확인 후 [사용자가 처음 예산을 등록하는 과정]의 화면 흐름, 입력 조건, 실패 복구와 완료 기준을 설계해 줘. 아직 정하지 않은 API와 데이터는 가정으로 표시해 줘.
- **기존** — 설치 확인 후 [목록에서 상세를 보고 돌아오는 과정]만 읽기 전용으로 진단해 줘. 기존 동작과 재현 조건, 최소 수정안, 회귀 시험을 정리해 줘.

### 한 도구만 연결하거나 다른 AI에서 설치하기

~~~text
현재 프로젝트에만 https://github.com/developerseol/-ux-ui-playbook.git 을 프로젝트 밖 임시 폴더에 복제해 검토한 뒤 설치해 줘. 지금 실행 중인 도구가 Codex면 --tool codex --instructions, Claude Code면 --tool claude --instructions를 사용해. 그 외에는 --tool generic만 사용하고 지침 문서를 수정하지 마. 받은 폴더에서 python3 install.py --target "현재 프로젝트 절대경로" 뒤에 고른 옵션과 --update-known --check를 붙여 검사해. 지침 경로와 변경 계획이 기존 정책과 호환될 때만 --check를 빼고 적용한 뒤 다시 검사해 Pending 0을 확인해. 기존 내용을 덮어쓰거나 전역 설정과 제품 코드를 변경하거나 커밋하지 마. 연결한 지침과 스킬 경로를 알려 주고 해당 ux-playbook/SKILL.md를 직접 읽어 줘. generic 경로는 docs/ux-playbook/skills/ux-playbook/SKILL.md야.
~~~

### 지침 문서에 들어가는 내용

설치 요청문은 두 도구를 함께 연결합니다. 아래는 Codex 기본 경로의 실제 블록입니다. Claude Code는 경로만 `.claude/skills`로 바꿉니다. 수동으로 다시 붙일 필요가 없습니다.

~~~md
<!-- ux-playbook:begin -->
## UX/UI Playbook

- 웹·모바일 UI 설계, 구현, 리팩토링, 리뷰 요청에만 적용한다. 프로젝트 루트 기준 `.agents/skills/ux-playbook/SKILL.md`를 먼저 읽고 같은 폴더의 `decisions.md`와 `principles.md`에서 해당 규칙을 선택한다.
- 기존 명세·토큰·컴포넌트·API 계약을 보존한다. 프로젝트 지침과 충돌하면 해당 지침을 우선하고 차이를 알린다. 진단·설계·리뷰만 요청받으면 코드를 변경하지 않는다.
- 구현 후 핵심 과업의 성공·빈 상태·실패와 복구, 키보드와 화면 폭을 확인한다. 실제 검증 결과와 미확인 항목을 구분해 보고한다.
<!-- ux-playbook:end -->
~~~

- Codex는 루트 AGENTS.md를 사용합니다. 비어 있지 않은 AGENTS.override.md가 있으면 그 파일을 사용합니다. Claude Code는 루트 CLAUDE.md를 우선하고 기존 .claude/CLAUDE.md만 있으면 그 파일을 사용합니다. 기존 AGENTS.md만 있는 프로젝트에서 CLAUDE.md를 처음 만들면 기존 규칙을 이어받도록 @AGENTS.md를 추가합니다. 한 도구만 쓸 때는 both를 codex 또는 claude로 바꾸고 그 도구의 지침과 스킬만 확인하라고 요청하세요.
- 지침 변경 없이 자료만 설치하려면 --instructions를 생략합니다. 다른 도구는 --tool generic으로 바꾸고 --instructions와 두 지침 연결 요청을 제외합니다. docs/ux-playbook/skills/ux-playbook/SKILL.md를 직접 읽도록 지시합니다.
- 설치 확인과 세션의 지침 인식은 별개입니다. 새 세션에서 “코드 수정 없이 이 화면에 적용할 프로젝트 지침 파일과 UI 규칙 두 가지를 실제 경로와 함께 알려 줘”로 확인하세요. 하위 경로 지침이나 사용자 설정도 확인합니다. 자동 인식이 안 되면 설치된 SKILL.md를 직접 지정하세요.
- 신규 프로젝트는 설치 뒤 사용자와 첫 과업을 적고 신규 구현 요청문을 사용하세요. 기존 프로젝트는 먼저 진단만 실행하고 수정할 경로를 정한 뒤 리팩토링 요청문을 사용하세요. 아래 전략 비교 사례는 본인 서비스에 맞게 바꾸세요.


설치가 끝나면 프로젝트에서 새 세션을 열고 Codex는 `$ux-playbook`, Claude Code는 `/ux-playbook` 뒤에 아래 요청을 붙입니다. 자동 인식이 안 되면 설치된 SKILL.md를 직접 읽도록 요청하세요. 다른 AI는 `docs/ux-playbook/skills/ux-playbook/SKILL.md`를 읽도록 지정합니다. GUI만 있는 채팅에서는 로컬 설치가 제한될 수 있습니다.

학습할 때는 설치된 `docs/ux-playbook/guide.html`을 브라우저로 여세요. ‘요청문 만들기’에서 작업과 목표를 고른 다음 ‘요청법 12개’와 용어 사전으로 구체화해 보세요.

## 2. 최초 프로젝트 시작 가이드

1. 누가 어떤 일을 끝낼지 정합니다. 예를 들어 “처음 방문한 사람이 두 전략의 같은 기간 수익률과 낙폭을 비교하고 상세를 확인한다”입니다.
2. 아래 문장의 첫 줄을 내 서비스에 맞게 바꿉니다. 기술 스택, 데이터 명세, 참고 이미지가 있으면 경로를 덧붙이세요.
3. 핵심 경로 하나를 먼저 구현합니다. 웹은 비교 밀도와 키보드, 모바일은 손이 닿는 위치와 복귀를 봅니다. 구현 전 설계만 필요하면 ‘설계만, 파일 변경 금지’를 지정하세요.
4. 첫 화면에서 실제 과업을 끝낼 수 있는지 확인하고 검증된 패턴을 공용 컴포넌트로 확장합니다.

~~~text
처음 방문한 사람이 두 전략의 같은 기간 수익률과 낙폭을 비교하고 상세를 확인하게 해 줘.
ux-playbook 신규 구현 모드로 진행해. 프로젝트 명세에서 사용자 목표와 완료 기준을 뽑고 첫 진입부터 복귀까지 흐름을 그려 줘. 스킬 폴더의 decisions.md와 principles.md에서 관련 규칙을 고르고 참고 이미지에서 적용할 점 두 가지와 제외할 점을 설명해. 웹과 모바일에서 정보 순서와 조작 방법을 정하고 기존 기술 스택을 지켜 한 경로를 구현해. API가 없으면 가상 데이터임을 표시해. 첫 사용·검색 결과 없음·처리 중·실패·재시도·완료를 시험한 뒤 화면과 검증 결과를 보고해.
~~~

**받아야 할 결과** — 사용자 흐름, 상태별 화면과 문구, 토큰과 공용 부품, 실행 가능한 핵심 경로, 테스트 증거와 미연동 목록. 화면 수와 예쁜 정도만으로 완료를 판단하지 않습니다.

## 3. 진행 중인 프로젝트 리팩토링 가이드

1. 작업 중인 변경을 확인하고 프로젝트 규칙에 따라 별도 브랜치를 사용합니다. 기준 커밋과 대상 경로를 적습니다.
2. 먼저 진단만 합니다. 관찰한 문제와 예상되는 위험을 구분하고 같은 데이터로 비교할 기준을 남깁니다.

~~~text
ux-playbook 진단 전용. 파일을 바꾸지 마. 현재 목록에서 상세로 갔다가 돌아오는 경로를 점검해. 관련 명세와 변경 중인 파일, 라우트, 권한, API, 계산식, 이벤트, 공용 컴포넌트 영향 범위를 찾아 줘. 현재 정렬·필터·초점·스크롤과 요청 횟수를 기록해. 실제 재현한 문제와 추정, 기존 결함과 새 회귀를 나누고 P0~P2별 최소 변경안, 회귀 테스트와 원복 단위를 제시해.
~~~

3. 우선순위가 높은 경로부터 작은 변경 단위로 구현합니다. 아래의 예시 문제를 진단에서 확인한 결함으로 바꾸세요.

~~~text
ux-playbook 리팩토링 모드. 상세에서 돌아올 때 목록 정렬과 초점이 초기화되는 문제만 수정해. 먼저 재현하고 회귀 테스트를 추가해. 재현되지 않으면 추정으로 코드를 바꾸지 말고 조건을 보고해. 기존 디자인 토큰과 컴포넌트를 재사용하고 API·권한·URL 계약·계산식·분석 이벤트와 작업 중인 변경을 보존해. 같은 데이터와 화면 폭에서 전후를 비교하고 인접 화면까지 재검증해. 변경 파일, 증거, 미실행 항목과 원복 방법을 남겨 줘.
~~~

4. 같은 환경으로 전후를 비교합니다. 예를 들어 ‘낙폭순 정렬 → 두 번째 항목 열기 → 뒤로’에서 행 순서, 위치, 초점이 보존되어야 합니다. 공유 컴포넌트를 바꿨다면 다른 사용처도 검사합니다. 실패하면 해당 변경 단위만 되돌릴 수 있게 남겨 둡니다.

## 4. 구현과 독립 리뷰

같은 모델이 구현 직후 자체 검토하거나, Claude Code가 구현한 변경을 Codex에 넘길 수 있습니다. 두 번째 도구가 같은 변경분을 볼 수 있게 브랜치와 기준 커밋, 실행 방법, 가상 데이터를 전달하세요. [리뷰·수정·재검증 문장](PROMPTS.md)을 사용합니다.

|우선순위|예시|처리|
|---|---|---|
|P0|저장 중복, 다른 대상 삭제|출시 보류 후 원인과 데이터 영향 확인|
|P1|모바일 키보드로 저장 불가, 오류 후 복구 불가|핵심 경로 수정 후 재시험|
|P2|간격 불일치, 중복된 안내|사용 빈도와 비용을 비교해 개선|

미실행 항목은 남은 위험으로 기록합니다. 실제 사용성 개선은 성공률, 소요 시간, 오류 횟수 등을 같은 과업에서 관찰해 판단합니다.

## 5. 어떤 기준을 쓰나요?

[판단 기준](skills/ux-playbook/decisions.md)에서 기본 동작을 정하고 [설계 원칙](skills/ux-playbook/principles.md)의 문장 01, 웹 02, 모바일 03에서 해당 항목을 고릅니다. [실전 검증](skills/ux-playbook/field-tests.md)으로 확인합니다. [참고 문헌](skills/ux-playbook/references.md)은 출처 확인용입니다.

|원하는 작업|실행할 스킬|
|---|---|
|신규 구현, 리팩토링, 종합 검토|ux-playbook|
|웹 목록·탐색 / 모바일 입력·시트|web-ui-design / mobile-ui-design|
|수치·차트 / 한국어 문구|dashboard-design / ux-writing|
|변경 검토 / 동작 검증|design-review / design-qa|

![웹에서 전략을 같은 열에 맞춰 비교하는 예시](skills/ux-playbook/assets/web.png)

## 6. 수동 설치와 업데이트

~~~sh
git clone --depth 1 https://github.com/developerseol/-ux-ui-playbook.git ux-playbook-source
cd ux-playbook-source
python3 install.py --target "/path/to/project" --tool both --instructions --update-known --check
python3 install.py --target "/path/to/project" --tool both --instructions --update-known
python3 install.py --target "/path/to/project" --tool both --instructions --update-known --check
~~~

위 경로는 이미 존재하는 대상 폴더로 바꾸세요. 마지막에 Pending 0이 표시되면 복사가 끝났습니다. 설치 기록은 프로젝트에서 별도로 관리하세요. 복사한 파일은 원격 변경을 자동으로 따라가지 않습니다.

- codex 옵션은 .agents/skills, claude 옵션은 .claude/skills, both는 양쪽에 설치합니다. 새 세션에서 Codex는 $ux-playbook, Claude Code는 /ux-playbook 다음에 요청을 쓰세요.
- generic은 docs/ux-playbook/skills에 설치합니다. 다른 도구에는 이 경로의 ux-playbook/SKILL.md를 직접 읽고 적용해 달라고 하세요. 자동 발견 여부는 도구에 따라 다릅니다.
- 공통 자료는 docs/ux-playbook 아래에 두며 guide.html은 브라우저에서 여세요. examples/Comparison.jsx는 React와 Tailwind용입니다. 수익률 입력은 퍼센트 단위입니다.
- 같은 내용은 건너뜁니다. --update-known은 직전 배포본(06cd390)의 원본 해시와 일치하는 자료만 교체합니다. 직접 수정했거나 더 오래된 버전은 별도 폴더에 설치해 diff로 병합하세요. 제거 시 설치 전 diff를 기준으로 지침 블록과 추가 경로만 되돌리고 후속 편집은 유지하세요.
- 통합 지침 외 web-ui-design, mobile-ui-design, dashboard-design, ux-writing, design-review, design-qa를 개별 호출할 수 있습니다. 이미지는 통합 지침과 함께 설치됩니다. 이미지 입력이 어려우면 assets/README.md를 읽으세요.

[Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills)

설치기 회귀 검사는 툴킷 루트에서 `python3 -m unittest discover -s tests`로 실행합니다.

## 7. 실제 사용자 관점에서 다시 검증하기

[실전 검증 8개 주제](skills/ux-playbook/field-tests.md)에서 첫 사용, 인지 부담, 색상과 배치, 오류 복구, 대화형 AI, 참여 유도, 인터뷰, 성과 측정을 선택하세요. [요청문](PROMPTS.md)에는 반례 검토와 사용성 평가 준비 예시가 있습니다. 설치한 학습서의 ‘상황별 검증’에서는 같은 주제를 골라 요청문을 복사할 수 있습니다.

특정 배색이나 참여 비율을 모든 화면의 목표로 고정하지 않습니다.
