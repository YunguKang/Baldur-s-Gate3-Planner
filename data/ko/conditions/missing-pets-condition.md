---
id: missing-pets-condition
title_en: Missing Pets (condition)
title_ko: 쓰다듬기를 그리워함 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Missing_Pets_(condition)
source_revision: 447073
source_lastmod: '2026-11-28T13:55:31Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No stack type (temp)
- No stack priority (temp)
- Has status groups
- Has tick type
- Has status properties
- Conditions with shared stack IDs
- Conditions
uids:
- HAG_MISSING_PETS
- FEARED
---

# 쓰다듬기를 그리워함 (상태) (Missing Pets (condition))

**쓰다듬기를 그리워함**

- 이동할 수 없다.
- 영향받은 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.

[공포](technical/frightened-status-group.md)

## 기술 정보

UID

`HAG_MISSING_PETS`

[중첩 ID](../core-rules/conditions.md): `FEARED`

[상태 그룹](../core-rules/status-groups.md): [SG_Frightened](technical/frightened-status-group.md), [SG_Condition](technical/sg-condition.md), [SG_Fleeing](technical/fleeing-status-group.md)

[지속 시간 감소](../core-rules/conditions.md): 턴 종료 시

[추가 속성](../core-rules/conditions.md): [InitiateCombat](technical/status-properties-initiatecombat.md), [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 쓰다듬기를 그리워함의 출처

- [쓰다듬기를 그리워함](../items/consumables/missing-pets.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `FEARED`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [명령: 도주](command-flee-condition.md) | • 가능한 가장 빠른 수단으로 주문시전자에게서 최대한 멀리 이동해야 한다.<br>• [행동](../core-rules/resources.md), [추가 행동](../core-rules/resources.md), [반응](../core-rules/resources.md)을 할 수 없다. |
| [겁에 질림](fearful.md) | • [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 공포의 근원에게서 달아나야 하며 다른 행동을 할 수 없다.<br>• 대상은 공포의 근원이 보이지 않는 곳에서 턴을 마치면 [내성 굴림](../core-rules/saving-throws.md)을 굴려 이 효과를 떨쳐낼 수 있다. |
| [겁에 질림](fearful-intimidating-presence.md) | • [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 공포의 근원에게서 달아나야 하며 다른 행동을 할 수 없다.<br>• 대상은 공포의 근원이 보이지 않는 곳에서 턴을 마치면 [내성 굴림](../core-rules/saving-throws.md)을 굴려 이 효과를 떨쳐낼 수 있다. |
| [겁에 질림](fearful-eyebite.md) | • [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다.<br>• 공포의 근원에게서 달아나야 하며 다른 행동을 할 수 없다.<br>• 대상은 공포의 근원이 보이지 않는 곳에서 턴을 마치면 [내성 굴림](../core-rules/saving-throws.md)을 굴려 이 효과를 떨쳐낼 수 있다. |
| 쓰다듬기를 그리워함 | • 이동할 수 없다.<br>• 영향받은 개체는 [능력 판정](../core-rules/abilities.md)과 [명중 굴림](../core-rules/attacks.md)에 [불리점](../core-rules/advantage.md)을 받는다. |
