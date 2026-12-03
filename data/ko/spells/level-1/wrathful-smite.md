---
id: wrathful-smite
title_en: Wrathful Smite
title_ko: 분노의 강타
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Wrathful_Smite
source_revision: 405899
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Evocation spells
- Wisdom saving throws
- Actions
- Bonus actions
- Sources of Psychic damage
uids:
- Target_Smite_Wrathful
properties:
  Cost: Action
  Cost on hit: Bonus Action + Level 1 Spell Slot
  'Damage: 1~6': Normal weapon damage + 1d6 Psychic
  Details:
  - Attack Roll
  - 'WIS Save (Spell save DC) (On Save: Target takes full damage but isn''t frightened)'
  - 'Range: Normal weapon range'
  - Concentration
---

# 분노의 강타 (Wrathful Smite)

**분노의 강타**는 [1레벨 방출술 주문](../spells.md)이다. 주문시전자가 근접 무기에 분노를 실어, 명중 시 대상을 [공포](../../conditions/frightened.md) 상태로 만들 수 있다.

## 설명

공격할 때 무기가 당신의 분노를 흡수하여, 대상을 [공포](../../conditions/frightened.md) 상태로 만들 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **명중 시 비용**: [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~6**: 일반 무기 피해 + 1d6 [정신](../../core-rules/damage-types/psychic.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md)
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 피해를 전부 받지만 공포 상태가 되지 않는다)
  - 사거리: 일반 무기 사거리
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Smite_Wrathful`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 공포

**[공포](../../conditions/frightened.md)**

지속 시간: 2턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에도 [불리점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 1: [헥스블레이드](../../classes/subclasses/the-hexblade.md)
- 클래스 레벨 2: [팔라딘](../../classes/paladin.md)

아이템으로 부여:

- [보스의 은검](../../equipment/weapons/voss-silver-sword.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 추가 기능 정보는 [강타](../other/smite.md)를 참조.
