# 작업 계획: bg3.wiki 한국어 데이터베이스화

## 목표

[bg3.wiki](https://bg3.wiki/)의 게임플레이 정보를 카테고리별 폴더의 Markdown 파일로 옮기고 한국어로 번역해,
개인용(비영리) 프로그램 개발에 쓸 로컬 데이터베이스를 만든다.

## 확정된 결정 (2026-12-01)

| 항목 | 결정 |
|---|---|
| 범위 | 최종적으로 전체(인물·퀘스트·장소·가이드 포함). 우선 플래너 데이터부터 진행 |
| 용어 기준 | 게임 공식 한국어판 표기 |
| 번역 방식 | Claude 세션의 하위 에이전트(Fable 모델)로 번역, 메인 세션은 조율·검증 |
| 이용 목적 | 개인용 비영리 프로그램. 데이터는 CC BY-NC-SA 4.0으로 표기 ([LICENSE-DATA.md](../LICENSE-DATA.md)) |
| 영어 원문 | `data/en/`에 함께 보관 (업데이트 비교·재번역·검증용) |
| 폴더·파일명 | 영어 |
| 제외 | 이미지, 영상, 갤러리 |
| 유지 | Notes / Bugs 섹션 |
| 커밋 | 카테고리 단위 |

## 수집 규칙

- bg3.wiki의 robots.txt는 `/w/api.php`와 `?action=` 요청(원본 위키텍스트 포함), `Special:` 문서를 금지한다.
  따라서 `sitemap.xml`의 문서 목록을 기준으로 일반 문서 페이지(`/wiki/<문서명>`)의 HTML만 받는다.
- 요청은 순차적으로 2초 간격. 캐시(`.cache/`)는 커밋하지 않는다.
- HTML에 포함된 카테고리 목록(`wgCategories`)과 리비전 번호(`wgRevisionId`)를 기록해 분류와 업데이트 추적에 쓴다.

## 단계

1. **수집** — `tools/crawl.py`. 플래너 관련 허브 문서에서 링크로 2단계 이내에 닿는 문서를 먼저, 나머지는 그 뒤에 받는다.
2. **분류** — 위키 카테고리를 로컬 폴더로 매핑(`tools/taxonomy.py`). 한 문서가 여러 카테고리에 속하면 우선순위 규칙으로 하나를 고른다.
3. **변환** — HTML → 영어 Markdown(`data/en/`). 인포박스 속성은 프런트매터 `properties`로 추출.
4. **용어집** — 문서 제목과 규칙 용어의 영한 대응표(`data/glossary/terms.tsv`). 모든 번역이 이를 따른다.
5. **번역** — `data/ko/`. 숫자·주사위 표기·링크 주소·프런트매터는 원문 그대로 유지.
6. **검증·커밋** — `tools/verify.py`로 숫자·주사위 일치, 링크, 프런트매터를 검사한 뒤 카테고리 단위로 커밋.

## 진행 순서

1. 파일럿: 기본 규칙(core rules)
2. 플래너 데이터: 클래스·하위 클래스·특성, 종족, 배경, 특기, 주문, 상태, 장비
3. 아이템 전반, 크리처
4. 인물, 퀘스트, 장소, 가이드

## 파일 형식

```markdown
---
id: fireball
title_en: Fireball
title_ko: 화염구
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fireball
source_revision: 418518
retrieved: 2026-12-01
license: CC BY-NC-SA 4.0
wiki_categories: [Spells, Level 3 Spells, ...]
properties: { ... }     # 인포박스 속성 (영어 원문 유지)
---
# 화염구 (Fireball)
...
```

- 내부 링크는 저장소 안에 있는 문서면 상대 경로, 아직 없는 문서면 bg3.wiki 주소로 둔다. 문서가 추가되면 `tools/links.py`가 다시 연결한다.

## 용어 수정 방법

게임 공식 표기와 다른 용어를 발견하면 다음 순서로 고친다.

1. `data/glossary/terms.tsv`에서 해당 영어 항목의 `ko`를 고치고 `status`를 `verified`로 바꾼다.
2. `data/glossary/renames.tsv`에 `옛 표기<TAB>새 표기<TAB>메모`를 추가한다.
3. `python3 tools/termfix.py replace "옛 표기" "새 표기" --apply`로 번역된 모든 문서에 반영한다 (조사 자동 보정, 링크 주소·코드는 건드리지 않음).
4. `python3 tools/verify.py`로 검사한다.

## 번역 배치 실행

1. `python3 tools/jobs.py plan <섹션> <작업 폴더> --prompts` — 번역이 없거나 원문이 바뀐 문서를 배치(최대 7,000단어·40문서)로 묶고, 배치마다 번역 지시문(`.prompt.md`)을 만든다.
2. `python3 tools/terms.py subset <배치>.txt <배치>.gl.tsv` — 배치에 나오는 용어만 뽑은 용어집.
3. 번역 에이전트(Fable)가 지시문대로 `.cache/ko-staging/`에 번역하고 `verify.py`를 통과시킨 뒤, 새 용어를 `<배치>.newterms.tsv`에 적는다.
4. `python3 tools/finish_batch.py <배치>.txt <배치>.newterms.tsv` — 용어집 병합·정렬, 누적 용어 변경 적용, 링크 텍스트 통일, 검증 통과 문서를 `data/ko/`로 옮김.
5. 카테고리 단위로 커밋한다.

## 진행 상황 (2026-12-03 기준)

영어 원문: bg3.wiki 13,329개 문서 수집 완료 (변환 13,326개, 없는 문서 3개). 분류되지 않은 문서는 11개(`unsorted/`).

| 섹션 | 한국어 | 영어 |
|---|---|---|
| `backgrounds/` | 13 | 13 |
| `character-creation/` | 2 | 2 |
| `classes/` | 71 | 71 |
| `conditions/` | 4 | 1683 |
| `core-rules/` | 119 | 178 |
| `feats/` | 1 | 1 |
| `races/` | 91 | 106 |
| `spells/` | 612 | 665 |
| `features/` | 0 | 2513 |
| `equipment/` | 0 | 1188 |
| 전체 | 913 | 13326 |

- `feats/`는 모든 특기가 Feats 문서 한 곳에 정리되어 있어 1개 문서로 완료된다.
- 수집이 끝나면서 새로 추가된 문서(주문 효과 범위 `spells/areas`, 주문 플래그 `spells/technical`, 소환체 종족 등)는 번역 대기열에 들어 있다.
- 다음 순서: 상태(conditions) → 남은 기본 규칙·종족·주문 → 특성(features) → 장비(equipment) → 그 밖의 섹션.
- 번역은 Fable 모델 사용 한도 안에서 진행한다.

## 알려진 문제

- **표 칸 안의 붙어 버린 텍스트**: 위키 표 칸 안에 `<div>`로 나뉜 내용이 변환 시 붙어서 나온다 (예: `Bonus ActionPer turn`). 변환기를 고치면 영문 페이지 13,326개 중 5,817개가 바뀌어 이미 번역한 페이지와 다시 맞춰야 하므로, 번역이 끝난 뒤 한꺼번에 처리한다. 수정안은 `inline()`에서 `div`/`p`를 `<br>`로 감싸는 것.
- **Spike / Spikes**: `terms.py align`의 복수형 규칙이 "Spikes"(가시)를 인물 이름 "Spike"(스파이크)로 되돌린 적이 있다. 이런 경우 기본형을 동음이의어로 적거나 복수형 행을 `verified`로 둔다.
