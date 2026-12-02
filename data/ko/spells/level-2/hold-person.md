---
id: hold-person
title_en: Hold Person
title_ko: 인간형 포박
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Hold_Person
source_revision: 429155
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Enchantment spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Wisdom saving throws
- Actions
uids:
- Target_HoldPerson
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - WIS Save
  - 'Range: 18 m (60 ft)'
  - Concentration
---

# 인간형 포박 (Hold Person)

> 같은 효과의 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크 주문에 대해서는 [북풍의 움켜쥠](../../features/actions/clench-of-the-north-wind.md)을 참조.

**인간형 포박**은 [2레벨 환혹술 주문](../spells.md)이다. 주문시전자가 대상 [인간형](../../races/humanoid.md)을 제자리에 붙잡아 둘 수 있게 해 준다. 영향을 받은 크리처는 이동하거나 행동할 수 없고 공격에 더 취약해진다.

## 설명

인간형 적을 꼼짝 못 하게 붙잡습니다. 대상은 이동, 행동, 반응을 할 수 없습니다. 3 m (10 ft) 이내에서 하는 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 됩니다.

영향을 받은 크리처는 매 턴이 끝날 때 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)을 하여 이 상태를 끝낼 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)
  - 사거리: 18 m (60 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 2레벨을 넘는 주문 슬롯 레벨마다 대상 하나에게 추가로 영향을 준다.

## 기술 정보

UID

`Target_HoldPerson`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IgnorePreviouslyPickedEntities](https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 인간형 포박

**[인간형 포박](../../conditions/hold-person-condition.md)**

지속 시간: 10턴

[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 영향을 받은 개체는 [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.
- 이 개체에 대한 공격은 [명중 굴림](../../core-rules/attacks.md)에 자동으로 성공한다.
- 공격자가 사거리: 3 m (10 ft) 이내에 있으면 이 개체에 대한 공격은 항상 [치명타](../../core-rules/critical-hit.md)가 된다.
- 영향을 받은 개체는 모든 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.
- 영향을 받은 개체는 매 턴이 끝날 때 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)을 한다. 내성 굴림에 성공하면 상태가 제거된다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [워락](../../classes/warlock.md), [위저드](../../classes/wizard.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (극지와 숲)
- 클래스 레벨 5: [복수의 맹세](../../classes/subclasses/oath-of-vengeance.md)
- 클래스 레벨 7: [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 8: [비술 기사](../../classes/subclasses/eldritch-knight.md)

아이템으로 부여:

- [정지시키는 자](../../equipment/weapons/stillmaker.md) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [인간형 포박 두루마리](https://bg3.wiki/wiki/Scroll_of_Hold_Person)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 인간형 포박에는 주문 영창이 두 가지 있다. 하나는 *Ad Lapidē*로 라틴어로 "돌로"라는 뜻이고, 다른 하나는 *Non Moverē*로 "움직이지 마라!"라는 뜻의 라틴어 명령형이다.
