---
id: hold-monster
title_en: Hold Monster
title_ko: 괴물 포박
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Hold_Monster
source_revision: 393908
source_lastmod: '2026-11-28T13:23:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
- Bugs
uids:
- Target_HoldMonster
properties:
  Cost: Action + Level 5 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 괴물 포박 (Hold Monster)

**괴물 포박**은 [5레벨 환혹술 주문](../spells.md)이다. 주문시전자가 크리처를 마비시켜 행동하지 못하게 하고 공격에 취약하게 만들 수 있게 해 준다.

## 설명

크리처를 [마비](https://bg3.wiki/wiki/Hold_Monster_(condition))시킵니다. 대상은 [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md)하거나 [반응](../../core-rules/reactions.md)할 수 없습니다. 3 m (10 ft) 안에서 하는 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 됩니다.

언데드에게는 효과가 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 5레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_HoldMonster`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 괴물 포박

**[괴물 포박](https://bg3.wiki/wiki/Hold_Monster_(condition))**

지속 시간: 10턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받는 개체는 [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.
- 이 개체에 대한 공격은 [이점](../../core-rules/advantage.md)을 얻는다.
- 공격자가 3 m (10 ft) 안에 있으면 이 개체에 대한 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 된다.
- 영향을 받는 개체는 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.
- 영향을 받는 개체는 턴이 끝날 때마다 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 내성 굴림에 성공하면 상태가 사라진다.

## 습득 방법

클래스:

- 클래스 레벨 9: [바드](../../classes/bard.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문)

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [괴물 포박 두루마리](https://bg3.wiki/wiki/Scroll_of_Hold_Monster)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 버그

- 이 주문을 상위 시전하면 여러 크리처를 대상으로 지정할 수 있게 되지만, 주문에 `IgnorePreviouslyPickedEntities` 주문 플래그가 없어서 같은 크리처를 여러 번 선택할 수 있고, 그 크리처는 선택된 횟수만큼 내성 굴림을 해야 한다.
