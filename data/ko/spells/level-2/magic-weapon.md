---
id: magic-weapon
title_en: Magic Weapon
title_ko: 마법 무기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Magic_Weapon
source_revision: 413454
source_lastmod: '2026-11-28T13:23:26Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
uids:
- Target_MagicWeapon
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - Concentration
---

# 마법 무기 (Magic Weapon)

**마법 무기**는 [2레벨 변환술 주문](../spells.md)이다. 주문시전자가 무기에 비전 에너지를 불어넣어 마법 무기로 만들 수 있게 해 준다.

## 설명

무기에 비전 에너지를 불어넣습니다. 무기는 마법 무기가 되어 [명중 굴림](../../core-rules/attacks.md)과 [피해 굴림](../../core-rules/damage.md)에 +1 보너스를 받습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 2레벨을 넘는 주문 [슬롯 레벨](../spells.md) 두 단계마다 보너스가 1씩 증가한다 (예: 4레벨과 5레벨에서 +2, 6레벨에서 +3).

## 기술 정보

UID

`Target_MagicWeapon`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 마법 무기

**[마법 무기](https://bg3.wiki/wiki/Magic_Weapon_(condition))**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 무기가 마법 무기가 되어 [명중 굴림](../../core-rules/attacks.md)과 [피해 굴림](../../core-rules/damage.md)에 +1 보너스를 받는다.

## 습득 방법

클래스:

- 클래스 레벨 3: [위저드](../../classes/wizard.md), [전쟁 권역](../../classes/subclasses/war-domain.md) (권역 주문)
- 클래스 레벨 5: [팔라딘](../../classes/paladin.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [마법 무기 두루마리](https://bg3.wiki/wiki/Scroll_of_Magic_Weapon)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 마법 무기의 명중 및 피해 보너스는 [상위 시전](../../core-rules/upcasting.md)한 경우를 포함해 무기 고유의 강화 수치와 *중첩된다*.
