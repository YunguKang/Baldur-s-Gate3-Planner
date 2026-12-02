---
id: shadow-blade
title_en: Shadow Blade
title_ko: 그림자 검
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Shadow_Blade
source_revision: 446661
source_lastmod: '2026-11-28T13:24:19Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Spells that gain benefits at higher levels
- Bonus actions
- Sources of Psychic damage
- Bugs
- Item summoning actions
uids:
- Shout_ShadowBlade_Class
properties:
  Cost: Bonus Action + Level 2 Spell Slot
  'Damage: 2~16 + modifiers': 2d8 + Strength or Dexterity modifier Psychic
  Details: 'Range: Self'
---

# 그림자 검 (Shadow Blade)

> 이 주문으로 만들어지는 무기는 [그림자 검 (무기)](../../equipment/weapons/shadow-blade-weapon.md) 참조. 지속 효과 특성은 [그림자 검 (지속 효과 특성)](../../features/passive/shadow-blade-passive-feature.md) 참조.

**그림자 검**은 [2레벨 환영술 주문](../spells.md)이다. 시전자의 주 무기 손에 [정신](../../core-rules/damage-types/psychic.md) 피해를 주는 [그림자 검](../../equipment/weapons/shadow-blade-weapon.md)을 만들어 낸다.

## 설명

손에 그림자로 된 소검을 엮어 낸다. 이 검은 2d8 [정신](../../core-rules/damage-types/psychic.md) 피해를 준다.

[희미한 빛](../../conditions/lightly-obscured.md)이나 [어둠](../../conditions/heavily-obscured.md) 속에 있는 대상을 이 검으로 공격하면 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

그림자 검은 장착을 해제했다가 다시 장착할 수 있지만, 주문시전자가 계속 지니고 있어야 한다.*[참고: 버그]*

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 2~16 + 수정치**: 2d8 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [정신](../../core-rules/damage-types/psychic.md)
- **세부 정보**: 사거리: 자신

## 상위 레벨에서

- [상위 시전](../../core-rules/upcasting.md): 이 주문을 3레벨 또는 4레벨 주문 슬롯으로 시전하면 피해가 3d8 [정신](../../core-rules/damage-types/psychic.md)으로 증가한다.
- [상위 시전](../../core-rules/upcasting.md): 이 주문을 5레벨 또는 6레벨 주문 슬롯으로 시전하면 피해가 4d8 [정신](../../core-rules/damage-types/psychic.md)으로 증가한다.

## 기술 정보

UID

`Shout_ShadowBlade_Class`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 아이템: 그림자 검 (무기)

**[그림자 검](../../equipment/weapons/shadow-blade-weapon.md)** – 지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

피해: 2~162d8 [정신](../../core-rules/damage-types/psychic.md)

**속성**

- [소검](../../equipment/other/shortswords.md)
- [근접](../../lists/list-of-melee-weapons.md)
- [단순](../../equipment/weapons/weapons.md)
- [한손](../../equipment/weapons/weapons.md)

- 가격: 65 gp
- 무게: 0.9 kg (1.8 lb)

**특수 속성**

-
  - **[그림자 검](../../features/passive/shadow-blade-passive-feature.md)**: 이 검을 사용할 때 약간 가려짐 또는 심하게 가려짐 상태인 대상에 대한 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다.

## 습득 방법

클래스:

- 클래스 레벨 3: [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 7: [비전 괴도](../../classes/subclasses/arcane-trickster.md) (주문 교체를 통해)
- 클래스 레벨 8: [비술 기사](../../classes/subclasses/eldritch-knight.md)

아이템으로 부여:

- [그림자 검 반지](../../equipment/rings/shadow-blade-ring.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 시전자는 소환된 무기에 대한 숙련을 기본으로 가지므로, [소검](../../equipment/other/shortswords.md) 숙련이 없는 위저드와 소서러도 제대로 다룰 수 있다.
- 이 주문으로 만든 그림자 검 아이템은 주문을 준비 목록에서 빼더라도 긴 휴식 전까지, 또는 시전자가 의식 불명이 될 때까지 시전자의 소지품에 남는다. 따라서 하루를 시작할 때 시전한 뒤 나중에 더 쓸모 있는 주문으로 바꿀 수 있다. 다만 그렇게 하면 그림자 검의 피해가 2d8 [정신](../../core-rules/damage-types/psychic.md)으로 줄어들며, 상위 시전한 버전도 2레벨로 시전한 것처럼 취급된다.

## 버그

- 이 주문은 비전 괴도의 [환영술 및 환혹술 주문 목록](../lists/list-of-arcane-trickster-spells.md)에 제대로 포함되어 있지 않지만, 7레벨에 주문 교체를 통해 습득할 수는 있다.
- [용병](../../core-rules/hirelings.md)에게 이 주문을 시전하게 한 뒤, 그 용병의 소지품에 아무 아이템이나 넣고 곧바로 영혼을 소환 해제했다가 다시 고용하면, 누구나 쓸 수 있는 영구적인 [그림자 검](../../equipment/weapons/shadow-blade-weapon.md)이 용병의 소지품에 생긴다. 이를 한 번 더 반복하면 영구적인 그림자 검 두 자루를 얻어 쌍수로 들 수 있다. 이 방법으로 얻은 영구적인 그림자 검은 원래 상위 시전으로 만들었더라도 주문의 기본 피해만 사용하며, 제대로 다루려면 [숙련](../../core-rules/proficiency.md)이 필요하다. 이런 영구적인 그림자 검은 [전투마법사의 힘](https://bg3.wiki/wiki/Battlemage's_Power) 같은 여러 효과와 제대로 작동하지 않는다.
