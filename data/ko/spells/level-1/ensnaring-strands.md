---
id: ensnaring-strands
title_en: Ensnaring Strands
title_ko: 올가미 가닥
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strands
source_revision: 328653
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Strength saving throws
- Actions
- Sources of Slashing damage
uids:
- Target_MAG_Drow_EnsnaringStrike
properties:
  Cost: Action
  'Damage: 1~10 + modifiers': 1d10 + Strength modifier Slashing
  Details:
  - Attack Roll
  - STR Save
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Short rest'
---

# 올가미 가닥 (Ensnaring Strands)

**올가미 가닥**은 [1레벨 소환술 주문](../spells.md)이다. [올가미 타격](ensnaring-strike.md)과 비슷한 아이템 주문으로, [잔혹한 독침](../../equipment/weapons/cruel-sting.md)을 장비한 상태에서 시전할 수 있다.

## 설명

공격이 두껍고 끈적한 거미줄을 소환하며, 대상을 [거미줄로 묶을](../../conditions/enwebbed.md) 수도 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해: 1~10 + 수정치**: 1d10 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 근접: 1.5 m (5 ft)
  - 재충전: [짧은 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_MAG_Drow_EnsnaringStrike`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 거미줄에 걸림

**[거미줄에 걸림](../../conditions/enwebbed.md)**

지속 시간: 10턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이동할 수 없다.
- 이 크리처를 대상으로 한 [명중 굴림](../../core-rules/attacks.md)에는 [이점](../../core-rules/advantage.md)이 적용되고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받고 굴린다.

## 습득 방법

아이템으로 부여:

- [잔혹한 독침](../../equipment/weapons/cruel-sting.md)
