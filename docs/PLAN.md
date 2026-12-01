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
