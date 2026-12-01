# Baldur's Gate 3 Planner — 데이터베이스

[bg3.wiki](https://bg3.wiki/)의 게임플레이 정보를 Markdown으로 옮기고 한국어로 번역한 개인용 로컬 데이터베이스입니다.
개인용 비영리 프로그램 개발에 쓰기 위한 데이터이며, 공식 자료가 아닙니다.

- 계획과 결정 사항: [docs/PLAN.md](docs/PLAN.md)
- 번역 규칙: [docs/TRANSLATION_GUIDE.md](docs/TRANSLATION_GUIDE.md)
- 데이터 라이선스와 출처: [LICENSE-DATA.md](LICENSE-DATA.md) — **CC BY-NC-SA 4.0**, 원본 bg3.wiki 기여자

## 구조

```
data/
├── en/<section>/<slug>.md     # 영어 원문 (bg3.wiki에서 변환)
├── ko/<section>/<slug>.md     # 한국어 번역 (같은 경로)
├── glossary/terms.tsv         # 영한 용어집 (en, ko, status, confidence, note)
└── manifest/
    ├── sitemap.tsv            # bg3.wiki 문서 목록과 최종 수정 시각
    ├── pages.tsv              # 문서 제목 → 파일 경로(section/slug), 리비전
    └── redirects.tsv          # 위키 넘겨주기 문서 → 대상 문서
tools/
├── crawl.py      # sitemap 기반 수집 (robots.txt 준수, 순차 요청)
├── wikihtml.py   # HTML → Markdown 변환
├── taxonomy.py   # 위키 카테고리 → 섹션 폴더 규칙
├── build.py      # 캐시 → data/en 생성
├── links.py      # 내부 링크를 로컬 상대 경로로 연결
├── terms.py      # 용어 후보 수집, 용어집 병합
└── verify.py     # 번역 검증 (프런트매터, 링크, 숫자, 주사위, 구조)
```

### 섹션

| 섹션 | 내용 |
|---|---|
| `core-rules/` | 기본 규칙 (`abilities/` 능력치, `skills/` 기술, `surfaces/` 지형 효과) |
| `character-creation/`, `races/`, `backgrounds/` | 캐릭터 생성, 종족, 배경 |
| `classes/` | 클래스 (`subclasses/` 하위 클래스) |
| `features/` | 행동(`actions/`), 패시브(`passive/`), 일리시드 능력(`illithid-powers/`) |
| `feats/` | 특기 |
| `spells/` | 주문 (`level-0` … `level-6`, `lists/`) |
| `conditions/` | 상태 |
| `equipment/` | 무기, 방어구, 장신구 |
| `items/` | 소모품, 서적, 기타 아이템 |
| `creatures/`, `characters/`, `quests/`, `locations/`, `lore/`, `world/`, `lists/` | 그 밖의 문서 (2단계 이후 번역) |

## 파일 형식

각 문서는 YAML 프런트매터 + Markdown 본문입니다. `properties`(인포박스 속성)와 `uids`(게임 내부 ID)는 프로그램에서 읽기 쉽도록 영어 원문 그대로 둡니다.

```yaml
---
id: fireball
title_en: Fireball
title_ko: 화염구                 # ko 파일에만
translation: {status: draft, translator: fable, glossary: 0.1-draft}   # ko 파일에만
section: spells/level-3
source_url: https://bg3.wiki/wiki/Fireball
source_revision: 418518
source_lastmod: '2026-11-..'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories: [Spells, Level 3 Spells, Evocation spells, ...]
uids: [Projectile_Fireball]
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 8~48': 8d6 Fire
  Details: [DEX Save (On Save: Targets still take half damage.), 'Range: 18 m (60 ft)', ...]
---
```

## 다시 만들기

```bash
python3 tools/crawl.py          # 수집 (재시작 가능, .cache/에 저장)
python3 tools/build.py          # data/en 생성·갱신
python3 tools/links.py          # 링크 연결
python3 tools/verify.py         # 번역 검증
```

용어집의 `status`가 `draft`인 항목은 아직 게임 공식 한국어판과 대조하지 않은 표기입니다.
