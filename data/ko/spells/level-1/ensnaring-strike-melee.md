---
id: ensnaring-strike-melee
title_en: Ensnaring Strike (Melee)
title_ko: 올가미 타격 (근접)
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ensnaring_Strike_(Melee)
source_revision: 418244
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Strength saving throws
- Melee weapon attacks
- Actions
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Target_EnsnaringStrike
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Piercing (Per turn)
  Details:
  - Melee Weapon Attack Roll
  - STR Save (Spell save DC)
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 올가미 타격 (근접) (Ensnaring Strike (Melee))

> 이 주문의 원거리 버전은 [올가미 타격 (원거리)](ensnaring-strike-ranged.md)를 참고.

**올가미 타격 (근접)**은 [1레벨 소환술 주문](../spells.md)이다. 이 주문으로 주문시전자는 근접 무기 공격으로 적을 가시 덩굴에 옭아매고 턴마다 관통 피해를 줄 수 있다.

## 설명

공격으로 가시 덩굴을 소환해 대상을 [올가미에 걸림](../../conditions/ensnared-ensnaring-strike.md) 상태로 만들 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~6**: 일반 무기 피해+ 1d6 [관통](../../core-rules/damage-types/piercing.md) (턴마다)
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): [올가미에 걸림](../../conditions/ensnared-ensnaring-strike.md) 상태가 레벨마다 [관통](../../core-rules/damage-types/piercing.md) 피해를 1d6 추가로 준다.

## 기술 정보

UID

`Target_EnsnaringStrike`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 올가미에 걸림 (올가미 타격)

**[올가미에 걸림](../../conditions/ensnared-ensnaring-strike.md)**

지속 시간: 10턴

- 이동할 수 없고 턴마다 1d6 [관통](../../core-rules/damage-types/piercing.md) 피해를 받는다.
- 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다.
- [돕기](../../features/actions/help.md)를 받으면 해제된다.

## 습득 방법

아이템으로 부여:

- [가시 칼날](../../equipment/weapons/thorn-blade.md) (재충전: [긴 휴식](../../core-rules/resting.md))

이 주문은 다음 주문의 변형이다:<br>[올가미 타격](ensnaring-strike.md)

## 비고

- 이 주문은 [레인저](../../classes/ranger.md)의 [선호하는 적](../../features/other/favoured-enemy.md) 지속 효과인 [현상금 사냥꾼](../../features/passive/bounty-hunter.md)과 잘 어울린다.

## 버그

- 3레벨과 4레벨로 상위 시전하면 올가미에 걸림의 2레벨 버전이 잘못 적용된다.
