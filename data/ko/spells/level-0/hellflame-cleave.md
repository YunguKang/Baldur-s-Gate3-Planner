---
id: hellflame-cleave
title_en: Hellflame Cleave
title_ko: 지옥화염 가르기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Hellflame_Cleave
source_revision: 382684
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Dexterity saving throws
- Actions
- Sources of Fire damage
- Bugs
uids:
- Zone_MAG_Automaton_Human_Steelwatcher_HellfireCleave
properties:
  Cost: Action
  'Damage: 2~12': Normal weapon damage + 2d6 Fire
  Details:
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage.)'
  - 'AoE: 3 m (10 ft) Cone'
  - 'Creates Area: Hellfire'
  - 'Recharge: Short rest'
---

# 지옥화염 가르기 (Hellflame Cleave)

**지옥화염 가르기**는 [소마법](../spells.md)이다. [지옥불 대도끼](../../equipment/weapons/hellfire-greataxe.md)가 부여하는 고유 공격으로, 범위를 가르며 치명적인 지옥불로 뒤덮는다.

## 설명

지옥의 불길을 내뿜으며 적을 공격합니다.

지옥불은 [화염](../../core-rules/damage-types/fire.md) 피해에 대한 [저항](../../core-rules/resistances.md)과 [면역](https://bg3.wiki/wiki/Damage_types#Immunity)을 무시합니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 2~12**: 일반 무기 피해+ 2d6 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 효과 범위: 3 m (10 ft) 원뿔
  - 범위 생성: 지옥불
  - 재충전: [짧은 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`Zone_MAG_Automaton_Human_Steelwatcher_HellfireCleave`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), IsDefaultWeaponAction, [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 들끓는 지옥불

**[들끓는 지옥불](../../conditions/roiling-hellfire.md)**

지속 시간: 1턴

- 아베르누스의 심장에서 나온 불길이 이 개체를 휩싸 턴마다 6d6 [화염](../../core-rules/damage-types/fire.md) 피해를 입힌다.

## 범위: 지옥불

**[지옥불](../../core-rules/surfaces/hellfire.md)**지속 시간: 2턴효과 범위: 3 m (10 ft) 원뿔 턴마다 [저항](../../core-rules/resistances.md)과 [면역](../../core-rules/resistances.md)을 무시하는 6d6 화염 피해를 입힌다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 들끓는 지옥불 **[들끓는 지옥불](../../conditions/roiling-hellfire.md)**지속 시간: 지면 효과 위에 있는 동안 • 아베르누스의 심장에서 나온 불길이 이 개체를 휩싸 턴마다 6d6 [화염](../../core-rules/damage-types/fire.md) 피해를 입힌다.

## 습득 방법

아이템으로 부여:

- [지옥불 대도끼](../../equipment/weapons/hellfire-greataxe.md)

## 비고

- 이 무기 행동은 [추가 공격](../../features/passive/extra-attack.md)에서 공격으로 취급되지 않으며, 사용하려면 [행동](../../core-rules/resources.md) 하나를 온전히 써야 한다.
- 실제로는 소마법으로 분류되어 있어 예상 밖의 상호작용이 몇 가지 생긴다.
  - [주문 반격](../level-3/counterspell.md)을 당할 수 있다.
  - [소서러](../../classes/sorcerer.md)는 이 행동에 [변형 마법](../../features/other/metamagic.md)을 적용할 수 있다. 적용 가능한 선택지는 [신중한 주문](../../features/passive/metamagic-careful-spell.md), [연장 주문](../../features/passive/metamagic-extended-spell.md), [강화 주문](../../features/passive/metamagic-heightened-spell.md), [은밀한 주문](../../features/passive/metamagic-subtle-spell.md), 그리고 아마도 가장 중요한 [신속 주문](../../features/passive/metamagic-quickened-spell.md)이다.
  - [원소 친화: 피해](../../features/passive/elemental-affinity-damage.md)나 [원소 증강의 목걸이](../../equipment/amulets/necklace-of-elemental-augmentation.md)처럼 주문과 소마법에만 적용되는 피해 보너스의 효과를 받는다.
  - [비술 기사](../../classes/subclasses/eldritch-knight.md)의 [전쟁 마법](../../features/passive/war-magic.md)을 발동시킨다.
  - [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.
  - [격노 중](../../features/actions/rage.md)에는 시전할 수 없다.
- 들끓는 지옥불 상태는 무기 행동 자체와 그 행동이 만드는 [지옥불](../../core-rules/surfaces/hellfire.md) 지면 효과 양쪽에서 적용된다. 대상이 공격에 대한 내성 굴림에 성공하더라도 지면 효과 때문에 들끓는 지옥불에 걸린다.

## 버그

- 툴팁에는 지옥불이 저항과 면역을 무시한다고 적혀 있지만, 실제로는 무시하지 않는다.
- 이 공격은 명중 굴림을 하지 않으므로, 툴팁에 추가 피해가 표시되더라도 명중 굴림 유형을 확인하는 일부 추가 피해 원천의 효과를 받지 못한다. 다음이 여기에 해당한다.
  - [비전 시너지](../../conditions/arcane-synergy.md)
  - [대형 무기의 달인: 전력](../../features/passive/great-weapon-master-all-in.md)
  - [사냥꾼의 표식](../level-1/hunters-mark.md)
  - [준비](../../features/actions/prepare.md)
  - [분노](../../conditions/wrath.md)
