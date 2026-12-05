---
id: spectators-charm
title_en: Spectator's Charm
title_ko: 스펙테이터의 매혹
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Spectator's_Charm
source_revision: 447883
source_lastmod: '2026-11-28T13:54:59Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Conditions without sources
- Has status groups
- Conditions with shared stack IDs
- Conditions
uids:
- UND_SPECTATOR_CHARMED
- CHARMED
---

# 스펙테이터의 매혹 (Spectator's Charm)

**스펙테이터의 매혹**

- 약한 환혹술이 이 크리처가 스펙테이터를 공격하지 못하게 막고 있다. 피해를 조금이라도 받으면 풀릴 수 있다...

[매혹](technical/charmed-status-group.md)

## 기술 정보

UID

`UND_SPECTATOR_CHARMED`

[중첩 ID](../core-rules/conditions.md): `CHARMED`

[상태 그룹](../core-rules/status-groups.md): [SG_Charmed](https://bg3.wiki/wiki/SG_Charmed), [SG_Condition](technical/sg-condition.md), [SG_Charmed_Subtle](technical/sg-charmed-subtle.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `CHARMED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [현혹](beguiled.md) | • 이 크리처는 [라파엘](../creatures/raphael.md)에게 매혹되어 그를 공격이나 주문의 대상으로 삼을 수 없다. |
| [매혹](charmed.md) | • 주문시전자를 공격할 수 없다. 주문시전자는 대화 중 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 얻는다. |
| [악마의 복종](fiendish-obeisance.md) | • 영향을 받은 개체는 자신을 직접 조종하는 악마의 명령에 복종해야 한다. |
| 스펙테이터의 매혹 | • 약한 환혹술이 이 크리처가 스펙테이터를 공격하지 못하게 막고 있다. 피해를 조금이라도 받으면 풀릴 수 있다... |
