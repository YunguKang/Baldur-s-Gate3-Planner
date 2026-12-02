---
id: destructive-wave
title_en: Destructive Wave
title_ko: 파괴의 파도
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Destructive_Wave
source_revision: 365059
source_lastmod: '2026-11-28T13:23:56Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Constitution saving throws
- Actions
- Sources of Thunder damage
- Sources of Radiant damage
- Bugs
- Sources of Necrotic damage
uids:
- Shout_DestructiveWave
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 10~60': 5d6 Thunder + 5d6 Radiant
  Details:
  - 'CON Save (On Save: Targets still take half damage.)'
  - 'Range: 9 m (30 ft)'
  - 'Targets: Enemies only'
---

# 파괴의 파도 (Destructive Wave)

**파괴의 파도**는 [5레벨 방출술 주문](../spells.md)이다. 시전자가 거대한 충격파를 일으켜 적에게 피해를 주고 넘어뜨릴 수도 있게 해 준다.

## 설명

신성하거나 사악한 천둥의 충격파를 일으켜 주변의 적에게 피해를 주고 [넘어짐](../../conditions/prone.md) 상태로 만들 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 10~60**: 5d6 [천둥](../../core-rules/damage-types/thunder.md)+ 5d6 [광휘](../../core-rules/damage-types/radiant.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 9 m (30 ft)
  - 대상: 적만

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Shout_DestructiveWave`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 변형

- [파괴의 파도: 사령](https://bg3.wiki/wiki/Destructive_Wave:_Necrotic)
- [파괴의 파도: 광휘](https://bg3.wiki/wiki/Destructive_Wave:_Radiant)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 1턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없고, [근력](../../core-rules/abilities/strength.md)과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 얻는다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자신의 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 9: [폭풍 권역](../../classes/subclasses/tempest-domain.md) (권역 주문), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문)

그 밖의 습득 방법:

- [뼈를 뒤흔드는 천둥](https://bg3.wiki/wiki/Bone-shaking_Thunder)이 활성화된 [마코헤시키르](../../equipment/weapons/markoheshkir.md)로 부여 (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 이 주문은 적에게만 영향을 주므로 아군을 휘말리게 할 위험 없이 쓸 수 있다.
- 이 주문은 D&D 5e에서는 [팔라딘 주문](https://bg3.wiki/wiki/Paladin_spells)이지만 [폭풍 클레릭](https://bg3.wiki/wiki/Tempest_cleric)과 [빛 클레릭](https://bg3.wiki/wiki/Light_cleric)만 습득할 수 있다. D&D 5e에서 [팔라딘](../../classes/paladin.md)은 레벨 17이 되어야 5레벨 주문을 쓸 수 있기 때문이다.

## 버그

- 이 주문은 [천둥](../../core-rules/damage-types/thunder.md) 주문이 아니라 변형에 따라 [광휘](../../core-rules/damage-types/radiant.md) 또는 [사령](../../core-rules/damage-types/necrotic.md) 주문으로 분류된다. 따라서 폭풍 권역의 [파괴의 분노](../../features/passive/destructive-wrath.md)나 [뼈를 뒤흔드는 천둥](https://bg3.wiki/wiki/Bone-shaking_Thunder)의 추가 피해가 적용되지 않는다.
