---
id: pounce-panther
title_en: Pounce (Panther)
title_ko: 덮치기 (표범)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Pounce_(Panther)
source_revision: 449273
source_lastmod: '2026-11-28T13:25:06Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Actions
- Movement-expending actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_Pounce_Panther_Summon
properties:
  Cost: Action + Movement Speed
  'Damage: 2~16 + modifiers': 2d8 + Dexterity modifier Piercing
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
  - 'Recharge: Per turn'
---

# 덮치기 (표범) (Pounce (Panther))

> 이 문서는 표범의 공격에 관한 것이다. 다른 용법은 [덮치기 (동음이의)](https://bg3.wiki/wiki/Pounce_(disambiguation)) 문서를 참고.

**덮치기**는 [야생 변신: 표범](wild-shape-panther.md) 형상에서 쓸 수 있는 행동이다. 대상을 [넘어짐](../../conditions/prone.md) 상태로 만들어 [경정맥 타격](jugular-strike.md)에 취약하게 할 수 있다.

## 설명

대상에게 뛰어들어 물고, [넘어짐](../../conditions/prone.md) 상태로 만들 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [이동 속도](../../core-rules/resources.md)
- **피해: 2~16 + 수정치**: 2d8 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: [도약](jump.md) 거리
  - 재충전: 턴마다

## 상위 레벨에서

- 레벨 4에서 이 공격은 추가로 1d6 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 준다.
- 레벨 8에서 이 추가 피해는 1d8 [타격](../../core-rules/damage-types/bludgeoning.md)이 된다.
- 레벨 12에서 이 추가 피해는 1d10 [타격](../../core-rules/damage-types/bludgeoning.md)이 된다.

## 기술 정보

UID

`Projectile_Pounce_Panther_Summon`

주문 플래그

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 2턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처가 일어나려면 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 습득 방법

사용하는 크리처: [야생 변신: 표범](wild-shape-panther.md)

## 비고

- 사거리는 일반 [도약](jump.md) 거리와 같으며, 표범의 [근력](../../core-rules/abilities/strength.md) 14 기준으로 6.5 m (22 ft)이다. 도약 거리에 영향을 주는 수정치는 덮치기에도 적용된다.
- 일반 도약과 달리 덮치기의 이동 비용은 이동한 거리와 같다. [도약 강화](../../spells/level-1/enhance-leap.md) 같은 도약 거리 보너스가 있으면 덮치기의 사거리는 이동 속도에 의해 제한된다.
- 또한 [덮치기 (딜로포사우루스)](pounce-dilophosaurus.md)나 [짓누르는 비행](crushing-flight-owlbear-wild-shape.md) 같은 비슷한 야생 변신 덮치기 능력과 달리, 표범의 덮치기는 [행동](../../core-rules/resources.md) 하나를 온전히 소모한다.
- 덮치기는 [야생의 일격](../passive/wild-strike.md)과 [향상된 야생의 일격](../passive/improved-wild-strike.md)에서 공격으로 간주되지 않으므로, 같은 [행동](../../core-rules/resources.md)으로 덮치기와 공격을 함께 할 수 없다.

## 버그

- 게임 내 툴팁에는 피해가 [관통](../../core-rules/damage-types/piercing.md)이라고 나오지만 실제로는 [타격](../../core-rules/damage-types/bludgeoning.md)이다.
