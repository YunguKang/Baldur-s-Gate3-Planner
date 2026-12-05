---
id: improvised-melee-weapon
title_en: Improvised Melee Weapon
title_ko: 임기응변 근접 무기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Improvised_Melee_Weapon
source_revision: 419709
source_lastmod: '2026-11-28T13:23:36Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Class actions
- Actions
- Sources of Bludgeoning damage
- Common actions
uids:
- Throw_ImprovisedWeapon
properties:
  Cost: Action
  Damage: Object Bludgeoning
  Details:
  - Attack Roll
  - 'Melee: 1.5 m (5 ft)'
---

# 임기응변 근접 무기 (Improvised Melee Weapon)

> 참고: [임기응변 근접 무기 (추가 행동)](improvised-melee-weapon-bonus-action.md)

**임기응변 근접 무기**는 일반 [행동](../../core-rules/resources.md)으로, 사용자가 바닥이나 자신의 소지품에서 아이템이나 크리처를 집어 들어 즉석에서 공격할 수 있게 한다.

## 설명

아이템이나 크리처를 집어 들어 근접 공격에 사용합니다.

[근력](../../core-rules/abilities/strength.md)에 따라 들 수 있는 무게가 달라집니다. 무거운 아이템일수록 피해가 큽니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 물체 [타격](../../core-rules/damage-types/bludgeoning.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - 근접: 1.5 m (5 ft)

바닥의 물체를 집어 드는 범위는 효과 범위: 1 m (3 ft) 반경이다

- 피해:
  - [투척](../../equipment/weapon-properties/thrown.md) 속성이 있는 무기는 피해 굴림과 피해 유형이 그 무기의 근접 피해와 같다
  - 그 밖의 물체와 크리처는 던지는 물체의 무게[1]에 따라 피해가 정해진다:
    - 가벼운 물체: 무게: 10 kg (20 lb) 미만:<br>1d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해.
    - 중간 물체: 무게: 10 kg (20 lb) - 50 kg / 100 lb:<br>2d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해.
    - 무거운 물체: 무게: 50 kg (100 lb) 초과:<br>2d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해.
- 던진 물체나 크리처가 대상 무게의 절반보다 무거우면 대상은 2 m (7 ft) 밀려난다.[1]
- 던진 물체나 크리처가 대상보다 무거우면 대상은 [넘어짐](../../conditions/prone.md) 상태가 된다(내성 굴림 없음).[1]
- 크리처를 던지면 던져진 크리처에게 [넘어짐](../../conditions/prone.md)이 적용된다(내성 굴림 없음).

## 기술 정보

UID

`Throw_ImprovisedWeapon`

주문 플래그

AbortOnSecondarySpellRollFail, [AddFallDamageOnLand](../../spells/technical/addfalldamageonland-spell-flag.md), CombatLogSetSingleLineRoll, [IgnoreSilence](../../spells/technical/ignoresilence-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), InventorySelection, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), PickupEntityAndMove, [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 1턴

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 비고

- 크리처는 무게가 0.2⋅근력2 kg[2] 이하인 아이템과 다른 크리처를 집어 들 수 있다. 예를 들어 [근력](../../core-rules/abilities/strength.md) 수치가 18이면 즉석 무기의 무게 한도는 무게: 64.8 kg (129.6 lb)이다.
  - 보통의 인간형(무게: 75 kg (150 lb))을 집어 들려면 근력이 20 이상이어야 한다.
- [추가 공격](../passive/extra-attack.md)을 발동시킨다.
- 추가 공격을 발동시킨 뒤 자유 공격으로 쓸 수 있다.
- [광전사](../../classes/subclasses/berserker.md)는 [임기응변 근접 무기 (추가 행동)](improvised-melee-weapon-bonus-action.md)을 통해 추가 행동으로 쓸 수 있다.
- **임기응변 근접 무기**는 근접 비무장 공격으로 취급된다.
  - [술집 싸움꾼](../passive/tavern-brawler.md) 재주는 임기응변 근접 무기를 강화한다.
- 근력이 높은 캐릭터는 이 능력으로 다른 크리처와 물체를 원하는 위치로 옮길 수 있다. 다만 보통은 그 크리처나 물체를 바닥에 내리치게 된다. 행동을 취소하면 공격하지 않고 옮길 수 있으며, 이때는 이동만 소모하고 행동은 쓰지 않는다(단, 임기응변 근접 무기를 시도하려면 행동이 있어야 한다).
  - 빠른 이동 시스템을 이용하면 이 특성으로 크리처나 물체를 더 멀리 옮길 수도 있다. 근접 무기로 쓸 물체/크리처를 옮기는 도중에 원하는 위치로 재빨리 빠른 이동을 한다. 공격을 끝내기 전에 빠른 이동에 성공하면 자신과 들고 있던 크리처가 함께 순간이동한다. 원래 위치로 돌아갈 길이 없으면 NPC는 새 위치에 그대로 머물게 되므로, 플레이어는 빠른 이동 지점 한 곳에 상인을 모아 편리한 거점을 만들 수 있다.
  - 이를 이용해 일부 전투를 훨씬 쉽게 만들 수 있다. 예를 들어 고타쉬를 높은 난간으로 데려가 바닥으로 던지면 즉사시킬 수 있다.

## 비고 및 각주

1. ↑ 1.0 1.1 1.2 이 무게는 크리처가 장착한 아이템이나 크리처의 소지품 또는 보관함 안에 든 아이템의 영향을 받지 않는다. 집어 들거나 소지품에 넣을 때의 무게가 아니라 물체/크리처 자체만의 무게다. 이 무게는 **"살펴보기 -> 상세 정보"**를 눌러 **"무게: "** 항목에서 확인할 수 있다.
2. ↑ `Scripts/thoth/helpers/CommonConditions.khn`에 있는 `CanImprovisedWeaponWeight()`의 정의에서.
