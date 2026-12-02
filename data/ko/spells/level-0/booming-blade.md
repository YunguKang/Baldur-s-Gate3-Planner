---
id: booming-blade
title_en: Booming Blade
title_ko: 굉음의 칼날
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Booming_Blade
source_revision: 441921
source_lastmod: '2026-11-28T13:28:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Evocation spells
- Spells that gain benefits at higher levels
- Melee weapon attacks
- Actions
- Sources of Thunder damage
- Bugs
- Spells that can be cast while silenced
- Patch 8 content
uids:
- Target_BoomingBlade_ClassSpell
properties:
  Cost: Action
  'Damage: 1~8': Normal weapon damage + 1d8 Thunder (When the target moves)
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Normal weapon range'
  - 'Recharge: Per action'
---

# 굉음의 칼날 (Booming Blade)

**굉음의 칼날**은 [소마법 (방출술)](../spells.md)이다. 시전자가 근접 무기로 타격하며, 대상이 그 뒤에 이동하면 추가 피해를 준다.

## 설명

무기로 타격해 적에게 공명을 남긴다. 적이 이동하면 1d8 [천둥](../../core-rules/damage-types/thunder.md) 피해를 입는다.

이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.

장착한 무기에 [숙련](../../core-rules/proficiency.md)이 필요하다

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~8**: 일반 무기 피해+ 1d8 [천둥](../../core-rules/damage-types/thunder.md) (대상이 이동할 때)
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 일반 무기 사거리
  - 재충전: 행동마다

## 상위 레벨에서

[캐릭터 레벨](../../core-rules/character-level.md) 5에서 피해가 다음과 같이 증가한다

피해: 3~24일반 무기 피해+ 1d8 [천둥](../../core-rules/damage-types/thunder.md)+ 2d8 [천둥](../../core-rules/damage-types/thunder.md) (대상이 이동할 때)

캐릭터 레벨 11에서 피해가 다음과 같이 증가한다

피해: 5~40일반 무기 피해+ 2d8 [천둥](../../core-rules/damage-types/thunder.md)+ 3d8 [천둥](../../core-rules/damage-types/thunder.md) (대상이 이동할 때)

## 기술 정보

UID

`Target_BoomingBlade_ClassSpell`

주문 플래그

IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 굉음의 칼날

**[굉음의 칼날](https://bg3.wiki/wiki/Booming_Blade_(condition))**

지속 시간: 1턴

- 영향을 받는 개체는 이동할 때 1d8 [천둥](../../core-rules/damage-types/thunder.md) 피해를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md), [워락](../../classes/warlock.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 워락](../../features/passive/magic-initiate-warlock.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 이 소마법은 무기 명중 굴림을 사용하므로 [추가 공격](../../features/passive/extra-attack.md)의 대상이 된다. 시전자가 일반 근접 공격을 할 수 있을 때면 언제든 대신 이 소마법을 시전할 수 있다. 다만 행동마다 한 번만 시전할 수 있다.
  - 이미 자기 턴을 시작한 캐릭터가 [파수꾼: 복수](../../features/passive/sentinel-vengeance.md) 지속 효과로 추가 공격을 얻으면, 그 캐릭터는 굉음의 칼날로 한 번 공격한 뒤 행동을 사용해 다시 한 번 공격할 수 있어, 행동마다 한 번이라는 제한을 우회한다.
- 게임의 다른 모든 소마법과 달리, 굉음의 칼날은 10레벨이 아니라 11레벨에 마지막 강화를 받는다.
- 피해에 무기의 피해가 포함되므로, 이 주문을 쓰면 주문의 피해 유형에 따라 발동하는 효과(예: [독살자의 로브](../../equipment/armour/poisoners-robe.md), [애도의 서리](../../equipment/weapons/mourning-frost.md))를 무기 피해로 발동시킬 수 있다.
- 굉음의 칼날은 상태를 부여하므로 [비전 시너지의 머리띠](../../equipment/headwear/diadem-of-arcane-synergy.md)가 [비전 시너지](../../conditions/arcane-synergy.md)를 부여하게 한다.
- 피해를 주는 소마법이므로 [비전 시너지의 반지](../../equipment/rings/ring-of-arcane-synergy.md)도 발동시킨다.
- 이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있지만, 마찬가지로 침묵 상태인 다른 크리처는 이 주문의 추가 [천둥](../../core-rules/damage-types/thunder.md) 피해에 면역이다.

## 버그

- 설명에는 표시되지 않지만 굉음의 칼날은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.
- 이 소마법은 [천둥](../../core-rules/damage-types/thunder.md) 주문으로 올바르게 분류되어 있지 않아 다음 효과와 함께 작동하지 않는다.
  - [뼈를 뒤흔드는 천둥](https://bg3.wiki/wiki/Bone-shaking_Thunder)
  - [파괴의 분노](../../features/passive/destructive-wrath.md)
  - [원소 숙련자: 천둥](../../features/passive/elemental-adept-thunder.md)
  - [폭풍의 심장: 천둥](../../features/actions/heart-of-the-storm-thunder.md)
  - [원소 증강의 목걸이](../../equipment/amulets/necklace-of-elemental-augmentation.md)
  - [절대적인 힘의 반지](../../equipment/rings/ring-of-absolute-force.md)
  - [예언: 우레 같은 박수](https://bg3.wiki/wiki/Prophecy:_Thunderous_Applause)
- 다른 일부 원소 효과는 다르게 구현되어 있어, 굉음의 칼날이 5레벨에 얻는 [천둥](../../core-rules/damage-types/thunder.md) 피해와 함께 작동한다. 그런 효과는 다음과 같다.
  - [원소 추진력의 장화](../../equipment/footwear/boots-of-elemental-momentum.md)
  - [호전적인 하늘의 장갑](https://bg3.wiki/wiki/Gloves_of_Belligerent_Skies)
  - [폭풍 후예의 힘의 모자](../../equipment/headwear/hat-of-storm-scions-power.md)
  - [원소 주입의 반지](../../equipment/rings/ring-of-elemental-infusion.md)
    - 또 다른 버그 때문에, 이 아이템들은 무기 자체가 원소 피해를 주지 않는 한(예: [원소 무기](../level-3/elemental-weapon.md)나 고유한 원소 피해 보너스) 명예 모드에서는 작동하지 *않는다*.
- 굉음의 칼날의 시전자와 대상 모두 "%%% Empty"라는 이름의 기술적 지속 효과를 받으며, 이는 한 턴 동안 각자의 주요 특성 목록에 표시된다.
