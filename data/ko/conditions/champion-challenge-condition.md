---
id: champion-challenge-condition
title_en: Champion Challenge (condition)
title_ko: 챔피언의 도전 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Champion_Challenge_(condition)
source_revision: 446345
source_lastmod: '2026-11-28T13:57:05Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has status properties
- Conditions
- Patch 8 content
uids:
- CHAMPION_CHALLENGE
- CHAMPION_CHALLENGE
---

# 챔피언의 도전 (상태) (Champion Challenge (condition))

**챔피언의 도전**

- 영향받은 개체는 자신에게 도전한 팔라딘을 공격하도록 강요받는다. 팔라딘이 아닌 대상에 대한 공격에는 [불리점](../core-rules/advantage.md)을 받는다.
- 개체가 팔라딘에게서 9 m (30 ft) 떨어지면 상태가 끝난다.

## 기술 정보

UID

`CHAMPION_CHALLENGE`

[중첩 ID](../core-rules/conditions.md): `CHAMPION_CHALLENGE`

[상태 그룹](../core-rules/status-groups.md): [SG_Taunted](technical/sg-taunted.md)

[추가 속성](../core-rules/conditions.md): [LoseControl](technical/status-properties-losecontrol.md), [LoseControlFriendly](technical/status-properties-losecontrolfriendly.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 비고

- 영향받은 파티원은 게임의 AI가 완전히 조종하며, 예상치 못한 방식으로 행동할 수 있다.

## 챔피언의 도전의 출처

- [챔피언의 도전](../features/actions/champion-challenge.md)
