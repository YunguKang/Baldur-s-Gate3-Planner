---
id: beguiled
title_en: Beguiled
title_ko: 현혹
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Beguiled
source_revision: 446249
source_lastmod: '2026-11-28T13:55:59Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No stack priority (temp)
- No status properties (temp)
- Honour mode
- Bugs
- Conditions with shared stack IDs
- Conditions
uids:
- LOW_RAPHAEL_CHARMED
- CHARMED
---

# 현혹 (Beguiled)

이 문서는 [명예 모드](../core-rules/difficulty.md) 전용 콘텐츠를 다룬다.

**현혹**

- 이 크리처는 [라파엘](../creatures/raphael.md)에게 매혹되어 공격이나 주문의 대상으로 그를 지정할 수 없다.

## 기술 정보

UID

`LOW_RAPHAEL_CHARMED`

[중첩 ID](../core-rules/conditions.md): `CHARMED`

## 버그

- 이 매혹 변형은 올바른 [매혹 상태 그룹](technical/charmed-status-group.md)이 없어, 일반적인 수단으로는 제거하거나 막을 수 없다.

## 현혹의 출처

- [현혹의 질책](../spells/level-6/beguiling-rebuke.md)

## 중첩 ID가 같은 상태

다음은 [중첩 ID가](../core-rules/conditions.md) `CHARMED`인 상태로, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| 현혹 | • 이 크리처는 [라파엘](../creatures/raphael.md)에게 매혹되어 공격이나 주문의 대상으로 그를 지정할 수 없다. |
| [매혹](charmed.md) | • 주문시전자를 공격할 수 없다. 주문시전자는 대화 중 [매력](../core-rules/abilities/charisma.md) [판정](../core-rules/abilities.md)에 [이점](../core-rules/advantage.md)을 받는다. |
| [악마의 복종](fiendish-obeisance.md) | • 영향받은 개체는 자신을 직접 조종하는 악마의 명령에 복종해야 한다. |
| [스펙테이터의 매혹](spectators-charm.md) | • 미약한 마법이 이 크리처가 스펙테이터를 공격하지 못하게 막고 있다. 어떤 피해든 마법을 깨뜨릴 수 있다... |
