---
id: disintegrate
title_en: Disintegrate
title_ko: '분해'
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-6
source_url: https://bg3.wiki/wiki/Disintegrate
source_revision: 395280
source_lastmod: '2026-11-28T13:23:53Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 6 Spells
- Transmutation spells
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Force damage
uids:
- Projectile_Disintegrate
properties:
  Cost: Action + Level 6 Spell Slot
  'Damage: 50~100': 10d6 + 40 Force
  Details:
  - 'DEX Save (Spell save DC) (On Save: Damage is negated.)'
  - 'Range: 9 m (30 ft)'
---

# 분해 (Disintegrate)

**분해**는 [6레벨 변환술 주문](../spells.md)이다. 시전자가 단일 대상에게 막대한 [역장](../../core-rules/damage-types/force.md) 피해를 주고, 대상을 완전히 파괴할 수도 있게 해 준다.

## 설명

대상이 민첩 [내성 굴림](../../core-rules/saving-throws.md)에 실패하고 이 주문으로 생명력이 0이 되면, 부스러지는 재로 분해됩니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [6레벨 주문 슬롯](../spells.md)
- **피해: 50~100**: 10d6 + 40 [역장](../../core-rules/damage-types/force.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 피해를 받지 않는다.)
  - 사거리: 9 m (30 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Projectile_Disintegrate`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 11: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)

그 밖의 습득 방법:

- [6레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [분해 두루마리](https://bg3.wiki/wiki/Scroll_of_Disintegrate)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 설명이 암시하는 것과 달리, 분해된 대상에게서도 여전히 전리품을 얻을 수 있다.
- [네더브레인](../../creatures/the-netherbrain.md)은 이 주문으로 생명력이 0이 되어도 분해되지 않는다.
- [기절](../../conditions/stunned.md)이나 [인간형 포박](../../conditions/hold-person-condition.md)처럼 대상을 기절시키거나 의식을 잃게 하는 상태를 먼저 걸면 피해를 확실히 줄 수 있다.
