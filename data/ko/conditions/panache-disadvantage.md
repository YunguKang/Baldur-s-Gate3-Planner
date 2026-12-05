---
id: panache-disadvantage
title_en: 'Panache: Disadvantage'
title_ko: '위풍당당: 불리점'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Panache:_Disadvantage
source_revision: 444923
source_lastmod: '2026-11-28T13:56:58Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- No stack ID (temp)
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions
- Patch 8 content
uids:
- PANACHE
---

# 위풍당당: 불리점 (Panache: Disadvantage)

**위풍당당: 불리점**

- [위풍당당](../features/actions/panache.md)의 시전자를 제외한 모든 적에 대한 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. 또한 시전자 외의 적에게 [기회 공격](../features/passive/opportunity-attack.md)을 할 수 없다.

## 기술 정보

UID

`PANACHE`

## 비고

- 이 상태를 부여한 출처가 아닌 다른 누군가에게 공격받으면 상태가 제거된다. 즉, 해당 크리처에게 불리점을 준 로그가 아닌 누군가에게 공격받는 경우다.
- 이를 판단할 때 [IsHarmful](../spells/technical/isharmful-spell-flag.md) 플래그를 확인한다. 일부 주문은 이 플래그 없이 피해를 입힐 수 있으며, 이 경우 위풍당당: 불리점이 제거되지 않는다.

## 위풍당당: 불리점의 출처

- [위풍당당](../features/actions/panache.md)
