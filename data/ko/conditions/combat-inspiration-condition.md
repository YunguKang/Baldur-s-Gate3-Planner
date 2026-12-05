---
id: combat-inspiration-condition
title_en: Combat Inspiration (condition)
title_ko: 전투 고양감 (상태)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Combat_Inspiration_(condition)
source_revision: 446390
source_lastmod: '2026-11-28T13:54:37Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups (temp)
- No tick type (temp)
- No stack type (temp)
- No status properties (temp)
- Has stack priority
- Conditions with shared stack IDs
- Conditions
uids:
- BARDIC_INSPIRATION_COMBAT
- BARDIC_INSPIRATION_COMBAT_D8
- BARDIC_INSPIRATION_COMBAT_D10
- BARDIC_INSPIRATION
- Interrupt_CombatInspiration_Attack
- Interrupt_CombatInspiration_Damage
- Interrupt_CombatInspiration_Damage
---

# 전투 고양감 (상태) (Combat Inspiration (condition))

**전투 고양감**

- 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), 또는 [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.
- 다음 무기 공격의 피해, 또는 한 번의 공격에 대한 [방어력](../core-rules/armour-class.md)에 +1d6 보너스를 선택할 수도 있다
- 보너스는 고양감을 부여한 [바드의](../classes/bard.md) 레벨에 따라 달라진다

## 기술 정보

UID

`BARDIC_INSPIRATION_COMBAT`

`BARDIC_INSPIRATION_COMBAT_D8`

`BARDIC_INSPIRATION_COMBAT_D10`

[중첩 ID](../core-rules/conditions.md): `BARDIC_INSPIRATION`

[중첩 우선순위](../core-rules/conditions.md): 0

## 지속 효과: 용맹한 굴림

[용맹한 굴림](../features/passive/valiant-roll.md)

다음 [능력 판정](../core-rules/abilities.md)에 +1d6 보너스를 더한다.

효과가 발동하면 전투 고양감을 소모한다.

- 켜고 끌 수 있음

## 반응: 용맹한 공격

[용맹한 공격](../features/actions/valiant-attack.md) (바드의 고양감)

[명중 굴림](../core-rules/attacks.md)에 +1d6 보너스를 더한다.

효과가 발동하면 전투 고양감을 소모한다.

- UID `Interrupt_CombatInspiration_Attack`

## 반응: 용맹한 방어

[용맹한 방어](../features/actions/valiant-defence.md) (바드의 고양감)

[내성 굴림](../core-rules/saving-throws.md) 또는 [방어력](../core-rules/armour-class.md)에 +1d6 보너스를 더한다.

효과가 발동하면 전투 고양감을 소모한다.

- UID `Interrupt_CombatInspiration_Damage`

## 반응: 용맹한 피해

[용맹한 피해](../features/actions/valiant-damage.md) (바드의 고양감)

무기 공격에 +1d6의 추가 피해를 더한다.

효과가 발동하면 전투 고양감을 소모한다.

- UID `Interrupt_CombatInspiration_Damage`

## 전투 고양감의 출처

- [전투 고양감](../features/actions/combat-inspiration.md)

## 중첩 ID가 같은 상태

다음 상태는 [중첩 ID](../core-rules/conditions.md) `BARDIC_INSPIRATION`를 공유하며, 이 중 하나만 동시에 적용될 수 있다:

| 상태 | 효과 |
|---|---|
| [바드의 고양감](bardic-inspiration-condition.md) | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), 또는 [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.<br>• 보너스는 고양감을 부여한 [바드의](../classes/bard.md) 레벨에 따라 달라진다 |
| 전투 고양감 | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), 또는 [내성 굴림](../core-rules/saving-throws.md)에 +1d6 보너스를 더할 수 있다.<br>• 다음 무기 공격의 피해, 또는 한 번의 공격에 대한 [방어력](../core-rules/armour-class.md)에 +1d6 보너스를 선택할 수도 있다<br>• 보너스는 고양감을 부여한 [바드의](../classes/bard.md) 레벨에 따라 달라진다 |
| [향상된 바드의 고양감](improved-bardic-inspiration-condition.md) | • 바드의 고양감을 사용해 다음 [명중 굴림](../core-rules/attacks.md), [능력 판정](../core-rules/abilities.md), 또는 [내성 굴림](../core-rules/saving-throws.md)에 +1d12 보너스를 더할 수 있다. |
