# UX/UI Playbook KO

한국어 웹·모바일 화면을 설계하고 구현 결과까지 점검하는 툴킷입니다. 토스 공개 자료를 첫 기준으로 삼은 독립 프로젝트입니다. 토스 로고와 실제 고객 데이터는 포함하지 않습니다.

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
현재 열린 프로젝트의 루트를 먼저 확인해 줘. https://github.com/developerseol/-ux-ui-playbook.git 을 프로젝트 밖 임시 폴더에 git clone --depth 1로 받아 줘. 저장소 이름의 첫 하이픈을 유지해. README.md와 install.py, 스킬 내용을 검토하고 출처와 커밋을 기록해. 임시 폴더에서 python3 install.py --target "대상 프로젝트 절대경로" --tool both --check 를 실행해. Codex와 Claude Code를 모두 설치하되 다른 AI만 사용하는 경우 generic을 써. 충돌이 없으면 --check만 빼고 실행하고 같은 검사로 Pending 0을 확인해. 기존 설정과 AGENTS.md, CLAUDE.md, 전역 파일은 수정하지 말고 커밋하지 마. 충돌하면 덮어쓰지 말고 경로와 차이를 알려줘. 설치 위치별 SKILL.md 7개, ux-playbook/assets PNG 4개, decisions.md, docs/ux-playbook/guide.html을 확인해. 예시 이미지를 한 장 열어 관찰한 점과 호출 방법을 알려줘. 실행하지 못한 단계는 명시해.
~~~

설치가 끝나면 프로젝트에서 새 세션을 열고 Codex는 `$ux-playbook`, Claude Code는 `/ux-playbook` 뒤에 아래 요청을 붙입니다. 자동 인식이 안 되면 설치된 SKILL.md를 직접 읽도록 요청하세요. 다른 AI는 `docs/ux-playbook/skills/ux-playbook/SKILL.md`를 읽도록 지정합니다. GUI만 있는 채팅에서는 로컬 설치가 제한될 수 있습니다.

학습할 때는 설치된 `docs/ux-playbook/guide.html`을 브라우저로 여세요. ‘요청문 만들기’에서 작업과 목표를 고른 다음 ‘요청법 12개’와 용어 사전으로 구체화해 보세요.

## 2. 최초 프로젝트 시작 가이드

1. 누가 어떤 일을 끝낼지 정합니다. 예를 들어 “처음 방문한 사람이 두 전략의 같은 기간 수익률과 낙폭을 비교하고 상세를 확인한다”입니다.
2. 아래 문장의 첫 줄을 내 서비스에 맞게 바꿉니다. 기술 스택, 데이터 명세, 참고 이미지가 있으면 경로를 덧붙이세요.
3. 핵심 경로 하나를 먼저 구현합니다. 웹은 비교 밀도와 키보드, 모바일은 손이 닿는 위치와 복귀를 봅니다. 구현 전 설계만 필요하면 ‘설계만, 파일 변경 금지’를 지정하세요.
4. 첫 화면에서 실제 과업을 끝낼 수 있는지 확인하고 검증된 패턴을 공용 컴포넌트로 확장합니다.

~~~text
처음 방문한 사람이 두 전략의 같은 기간 수익률과 낙폭을 비교하고 상세를 확인하게 해 줘.
ux-playbook 신규 구현 모드로 진행해. 프로젝트 명세에서 사용자 목표와 완료 기준을 뽑고 첫 진입부터 복귀까지 흐름을 그려 줘. 토스 공개 지침을 우선하고 참고 이미지에서 적용할 점 두 가지와 제외할 점을 설명해. 웹과 모바일에서 정보 순서와 조작 방법을 정하고 기존 기술 스택을 지켜 한 경로를 구현해. API가 없으면 가상 데이터임을 표시해. 첫 사용·검색 결과 없음·처리 중·실패·재시도·완료를 시험한 뒤 화면과 검증 결과를 보고해.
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

토스의 [라이팅 원칙](https://toss.tech/article/8-writing-principles-of-toss), [앱인토스 UI/UX](https://developers-apps-in-toss.toss.im/design/consumer-ux-guide.md), TDS를 우선합니다. 웹 접근성과 표·큰 화면의 동작은 WCAG, APG, Carbon, Android 자료로 보완합니다. [출처와 적용 범위](skills/ux-playbook/decisions.md)를 확인하세요.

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
python3 install.py --target "/path/to/project" --tool both --check
python3 install.py --target "/path/to/project" --tool both
python3 install.py --target "/path/to/project" --tool both --check
~~~

위 경로는 이미 존재하는 대상 폴더로 바꾸세요. 마지막에 Pending 0이 표시되면 복사가 끝났습니다. 설치 기록은 프로젝트에서 별도로 관리하세요. 복사한 파일은 원격 변경을 자동으로 따라가지 않습니다.

- codex 옵션은 .agents/skills, claude 옵션은 .claude/skills, both는 양쪽에 설치합니다. 새 세션에서 Codex는 $ux-playbook, Claude Code는 /ux-playbook 다음에 요청을 쓰세요.
- generic은 docs/ux-playbook/skills에 설치합니다. 다른 도구에는 이 경로의 ux-playbook/SKILL.md를 직접 읽고 적용해 달라고 하세요. 자동 발견 여부는 도구에 따라 다릅니다.
- 공통 자료는 docs/ux-playbook 아래에 두며 guide.html은 브라우저에서 여세요. examples/Comparison.jsx는 React와 Tailwind용입니다. 수익률 입력은 퍼센트 단위입니다.
- 설치는 복사 방식입니다. 같은 내용은 건너뛰고 차이가 있으면 복사 전에 멈춥니다. 업데이트는 별도 폴더에 새 버전을 설치해 diff로 병합하세요. 제거할 때는 ADD 목록 중 이후 편집하지 않은 경로만 되돌리세요.
- 통합 지침 외 web-ui-design, mobile-ui-design, dashboard-design, ux-writing, design-review, design-qa를 개별 호출할 수 있습니다. 이미지는 통합 지침과 함께 설치됩니다. 이미지 입력이 어려우면 assets/README.md를 읽으세요.

[Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills)

설치기 회귀 검사는 툴킷 루트에서 `python3 -m unittest discover -s tests`로 실행합니다.

## 7. 실제 사용자 관점에서 다시 검증하기

[실전 검증 8개 주제](skills/ux-playbook/field-tests.md)에서 첫 사용, 인지 부담, 색상과 배치, 오류 복구, 대화형 AI, 참여 유도, 인터뷰, 성과 측정을 선택하세요. [요청문](PROMPTS.md)에는 반례 검토와 사용성 평가 준비 예시가 있습니다. 설치한 학습서의 ‘상황별 검증’에서는 같은 주제를 골라 요청문을 복사할 수 있습니다.

사례 발굴에 [슈퍼플래닝의 공개 교육 피드](https://www.instagram.com/ux_superplanning/)를 참고했습니다. 공개 예시는 자체 작성했으며 계정의 전체 내용을 검증했다는 의미는 아닙니다. 특정 배색 비율과 커뮤니티 참여 비율을 제품 공통 규칙으로 사용하지 않습니다.
