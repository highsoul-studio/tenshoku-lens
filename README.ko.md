<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner-ko-dark.png">
    <img src="docs/images/banner-ko-light.png" alt="tenshoku-lens: 일본 이직, 내 조건으로 공고마다 점수를 매깁니다" width="100%">
  </picture>
</p>

<p align="center">
  <a href="README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-en-off-dark.png"><img src="docs/images/lang-en-off-light.png" width="112" height="36" alt="English"></picture></a>
  <a href="README.ko.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ko-on-dark.png"><img src="docs/images/lang-ko-on-light.png" width="112" height="36" alt="한국어"></picture></a>
  <a href="README.ja.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-ja-off-dark.png"><img src="docs/images/lang-ja-off-light.png" width="112" height="36" alt="日本語"></picture></a>
  <a href="README.zh.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/lang-zh-off-dark.png"><img src="docs/images/lang-zh-off-light.png" width="112" height="36" alt="中文"></picture></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-141A26" alt="MIT">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-0E8A8A" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/Codex-AGENTS.md-2D5BD3" alt="Codex AGENTS.md">
  <img src="https://img.shields.io/badge/report-EN_·_KO_·_JA_·_ZH-8A4FB7" alt="EN KO JA ZH">
</p>

일본에서 이직하려면 보통 에이전트 서비스 여러 곳에 동시에 가입합니다. 리크루트 에이전트, doda, 워크포트, Geekly, 마이나비가 저마다 메일과 스카우트, 추천 공고를 보내고, 공고마다 연봉·잔업·요건을 적는 방식도 조금씩 다릅니다. tenshoku-lens는 Claude Code와 Codex에서 쓰는 플러그인으로, 이걸 대신 읽고 내가 중요하게 여기는 기준으로 점수를 매겨 리포트 한 장으로 정리합니다.

## 프롬프트 하나로 시작하기

빈 폴더에서 Claude Code를 열고 아래를 붙여 넣으세요. 에이전트가 빠진 준비물을 확인하고, 설치 전에는 먼저 묻고, 준비가 끝나면 인터뷰를 시작합니다.

```text
tenshoku-lens를 준비하고 일본 이직 리포트를 시작해 줘. 한 단계씩 진행하고, 무언가 설치하거나 설정을 바꾸기 전에는 먼저 나에게 물어봐.

1. 플러그인: tenshoku-lens 플러그인이 설치돼 있는지 확인해. 없으면 아래를 실행해.
   claude plugin marketplace add highsoul-studio/tenshoku-lens
   claude plugin install tenshoku-lens@tenshoku-lens
   설치 후에도 /tenshoku-lens:start 가 안 되면, Claude Code를 다시 시작하고 이 프롬프트를 다시 붙여 넣으라고 알려 줘.
2. Python: python3 가 실행되는지 확인해. 안 되면 내 OS에 맞는 설치 방법을 알려 줘.
3. 메일: 내 메일을 검색할 수 있는지(Gmail 또는 Outlook 커넥터) 확인해. 안 되면 연결 방법을 하나씩 안내하고 기다려. 연결하지 않겠다고 하면 메일을 채팅에 붙여 넣을게.
4. 브라우저: 구인 사이트에 이미 로그인된 브라우저를 쓸 수 있는지 확인해(예: Aside, ego lite, Claude in Chrome). 안 되면 선택지를 보여 주고 각각의 설치 안내를 알려 준 뒤 기다려. 비밀번호와 인증 코드는 절대 입력하지 마. 로그인은 내가 직접 할게.
5. 사이트: 내가 쓰는 에이전트 서비스를 묻고, 그 브라우저에서 하나씩 직접 로그인하게 해 줘.
6. /tenshoku-lens:start 를 실행해서 한국어로 인터뷰를 시작해.
```

<details>
<summary>Codex로 쓸 때</summary>

```text
tenshoku-lens를 준비하고 일본 이직 리포트를 시작해 줘. 한 단계씩 진행하고, 무언가 설치하거나 설정을 바꾸기 전에는 먼저 나에게 물어봐.

1. 이 폴더에 없으면 https://github.com/highsoul-studio/tenshoku-lens 를 clone하고, AGENTS.md를 읽고 그대로 따라 줘.
2. python3 가 실행되는지 확인해. 안 되면 내 OS에 맞는 설치 방법을 알려 줘.
3. MCP 서버로 내 메일(Gmail 또는 Outlook)을 검색할 수 있는지 확인해. 안 되면 Codex 설정에 추가하는 방법을 하나씩 안내하고 기다려. 연결하지 않겠다고 하면 메일을 채팅에 붙여 넣을게.
4. 구인 사이트에 이미 로그인된 브라우저를 쓸 수 있는지 확인해(예: Aside, ego lite). 안 되면 선택지를 보여 주고 각각의 설치 안내를 알려 준 뒤 기다려. 비밀번호와 인증 코드는 절대 입력하지 마. 로그인은 내가 직접 할게.
5. 내가 쓰는 에이전트 서비스를 묻고, 그 브라우저에서 하나씩 직접 로그인하게 해 줘.
6. 한국어로 인터뷰를 시작해.
```

</details>

마지막 줄의 언어를 바꾸면 인터뷰와 리포트를 영어, 일본어, 중국어로도 만들 수 있습니다.

## 흐름

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-ko-dark.png">
  <img src="docs/images/flow-ko-light.png" alt="인터뷰, 수집, 분석, 리포트" width="100%">
</picture>

1. 인터뷰. 한 번에 한 질문씩, 추천 답과 함께 묻습니다. 일본 국적인지 비자로 일하는지(어떤 재류자격인지), 하고 싶은 일, 연봉, 그리고 잔업·연봉·자사 프로덕트·통근·직무의 우선순위입니다. 순위는 40·20·15·15·10점 배점이 되고, 서류 통과 가능성 20점이 더해집니다. 리포트 모양도 이때 정합니다.
2. 수집. 쓰는 에이전트 서비스의 메일을 찾고, 로그인된 브라우저에서 추천 공고와 스카우트 페이지를 엽니다. 읽기만 합니다.
3. 분석. 양보할 수 없는 조건에 어긋나는 공고는 사유와 함께 제외 목록으로 보내고, 나머지는 점수를 매깁니다. 기준역에서의 통근 시간과 매달 확실히 받는 급여(기본급, 고정잔업수당, 고정 수당. 상여 제외)도 계산합니다.
4. 리포트. 모든 내용을 `data.json`에 묶고, 작은 스크립트가 어느 브라우저에서나 열리는 HTML 파일 한 장으로 만듭니다. 요청하면 휴대폰에서 볼 수 있는 비공개 Claude 아티팩트로도 만들어 줍니다.

## 리포트 화면

아래 화면은 함께 들어 있는 샘플 데이터입니다. 인물과 회사는 모두 가상입니다.

<img src="docs/images/light-ko.png" alt="리포트 전체 화면" width="100%">

<table>
  <tr>
    <td width="40%"><img src="docs/images/dark-ko.png" alt="다크 모드의 회사 카드"></td>
    <td width="40%"><img src="docs/images/matrix-ko.png" alt="조건 부합도와 합격 가능성"></td>
    <td width="20%"><img src="docs/images/mobile-ko.png" alt="모바일 화면"></td>
  </tr>
</table>

리포트에는 프로필 요약, 사이트별 프로필 점검(오래된 현재 연봉 같은 것), 회사 카드, 조건 부합도×합격 가능성 산점도, 통근 시간, 공고 하한과 실제 보장액 비교, 정렬되는 랭킹과 상세 패널, 사유별 제외 공고, 다음 할 일이 들어갑니다.

화면 언어는 영어, 한국어, 일본어, 중국어 간체이고 자동·라이트·다크 테마를 고를 수 있습니다. 필요 없는 구역은 숨길 수 있습니다.

```json
"display": { "lang": "ko", "theme": "dark", "hide": ["commute"] }
```

회사 메모나 사유처럼 데이터 안의 글은 에이전트가 고른 언어로 씁니다. 언어별 샘플은 `skills/report/references/`에 있습니다(`sample.json`이 영어, `sample.ko.json`, `sample.ja.json`, `sample.zh.json`).

## 준비물

| | 무엇 | 왜 |
|---|---|---|
| 에이전트 | Claude Code (또는 Codex) | 인터뷰와 분석을 진행합니다 |
| 메일 | 내 Claude 설정에서 연결한 Gmail 또는 Outlook 커넥터 | 에이전트 서비스의 메일을 찾습니다. 메일을 붙여 넣어도 됩니다 |
| 브라우저 | [Aside](https://aside.com), [ego lite](https://lite.ego.app/) ([GitHub](https://github.com/citrolabs/ego-lite)), Claude in Chrome | 로그인된 사이트를 읽습니다. Aside와 ego lite는 에이전트가 CLI로 조작합니다. PDF·캡처·본문 복사로 줘도 됩니다 |
| Python 3 | | HTML 리포트를 만듭니다. 없으면 템플릿을 열고 `data.json`을 붙여 넣습니다 |

## 직접 설치하기

Claude Code:

```text
/plugin marketplace add highsoul-studio/tenshoku-lens
/plugin install tenshoku-lens@tenshoku-lens
```

그다음 `/tenshoku-lens:start`를 실행합니다. 내려받은 폴더로 써 보려면 `claude --plugin-dir ./tenshoku-lens`를 씁니다.

Codex 등 다른 에이전트: 이 저장소를 clone해서 에이전트로 엽니다. 어떤 파일을 어떤 순서로 읽을지는 `AGENTS.md`에 있습니다.

## 만들어지는 파일

에이전트는 지금 폴더에 `tenshoku/` 폴더를 만듭니다.

| 파일 | 내용 |
|---|---|
| `tenshoku/config.json` | 인터뷰 답변과 점수표 |
| `tenshoku/jobs.json` | 공고마다 뽑은 사실 |
| `tenshoku/data.json` | 리포트에 필요한 모든 데이터 |
| `tenshoku/tenshoku-report.html` | 리포트 |

새 메일이 오면 다시 수집해 달라고 하면 됩니다. 새 공고를 더하고, 이미 있는 공고의 상태(지원, 불합격, 사퇴)를 고친 뒤 리포트를 다시 만듭니다.

## 휴대폰에서 보기

"휴대폰에서 보게 리포트를 아티팩트로 만들어 줘"라고 하면 Claude가 내 계정에 비공개 [아티팩트](https://code.claude.com/docs/en/artifacts)를 만들고 링크를 줍니다. 휴대폰에서 같은 Claude 계정으로 로그인하고 열면 됩니다. 리포트를 다시 만들면 같은 링크가 갱신됩니다. 아티팩트를 쓸 수 있는 요금제의 claude.ai 계정으로 Claude Code에 로그인돼 있어야 합니다. 그렇지 않거나 Codex를 쓰면 HTML 파일로 받습니다.

## 내 데이터, 그리고 에이전트가 하지 않는 일

`tenshoku/` 폴더에는 경력, 연봉, 지원 현황이 들어가고 `.gitignore`로 커밋에서 빠집니다. 에이전트가 읽은 메일과 공고는 사용 중인 AI 서비스(Claude, ChatGPT 등)로 전달됩니다. 만들어진 리포트는 HTML 파일 한 장이고 어디에도 데이터를 보내지 않습니다. 아티팩트로 만들어 달라고 하면 연봉과 지원 현황을 포함한 리포트 전체가 내 claude.ai 계정에 저장됩니다. 직접 공유하지 않는 한 나만 볼 수 있습니다. 구인표는 대부분 제3자 제공이 금지돼 있으니 리포트는 본인 검토용으로만 쓰세요.

에이전트는 대신 로그인하지 않고, 비밀번호와 인증 코드를 입력하지 않습니다. 특정 공고를 직접 요청하고 확인하기 전에는 지원, 사퇴, 답장을 하지 않습니다. OpenWork 같은 회사 평판 사이트는 약관상 자동 수집이 금지돼 있어 수집하지 않습니다. 회사 메모는 직접 적어 넣을 수 있습니다. 공고에 없는 숫자를 지어내지 않습니다.

## 저장소 구성

```
.claude-plugin/        plugin.json, marketplace.json
skills/
  start/               시작점과 준비물 확인
  interview/           인터뷰와 점수표
  collect/             메일과 로그인된 구인 사이트 읽기
  analyze/             점수, 제외, 통근, 실제 급여
  report/              데이터 스키마, 샘플, HTML 템플릿, 빌드 스크립트
AGENTS.md              Codex 등 다른 에이전트용 같은 절차
docs/images/           배너와 스크린샷 (샘플 데이터만)
```

## 기여

이슈와 풀 리퀘스트를 환영합니다. [CONTRIBUTING.md](CONTRIBUTING.md)를 봐 주세요.

## 라이선스

[MIT](LICENSE) © 2026 HIGHSOUL STUDIO
