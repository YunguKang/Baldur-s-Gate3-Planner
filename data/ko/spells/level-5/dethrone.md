---
id: dethrone
title_en: Dethrone
title_ko: 폐위
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Dethrone
source_revision: 369293
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Necromancy spells
- Spells that can be transcribed
- Constitution saving throws
- Actions
- Sources of Necrotic damage
uids:
- Projectile_CursedTome_Dethrone
properties:
  Cost: Action + Level 5 Spell Slot
  'Damage: 30~80': 10d6 + 20 Necrotic
  Details:
  - 'CON Save (DC 18) (On Save: Targets still take half damage.)'
  - 'Range: 30 m (100 ft)'
  - 'Recharge: Long rest'
---

# 폐위 (Dethrone)

**폐위**는 [5레벨 사령술 주문](../spells.md)이다. 단일 대상에게 막대한 [사령](../../core-rules/damage-types/necrotic.md) 피해를 주는 고유 주문이다. [위저드](../../classes/wizard.md)만 고유한 두루마리에서 [필사](../../core-rules/transcribing-scrolls.md)해 이 주문을 배울 수 있다.

## 설명

위브의 가닥을 잡아당겨 적의 본질 자체를 찢어발깁니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [5레벨 주문 슬롯](../spells.md)
- **피해: 30~80**: 10d6 + 20 [사령](../../core-rules/damage-types/necrotic.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 18) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다.)
  - 사거리: 30 m (100 ft)
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Projectile_CursedTome_Dethrone`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

그 밖의 습득 방법:

- [5레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [폐위 두루마리](https://bg3.wiki/wiki/Scroll_of_Dethrone)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 이 주문의 내성 난이도는 시전자의 실제 [주문 내성 난이도](../../core-rules/dice-rolls.md)와 관계없이 항상 18이다.
  - 위저드의 주문책에 [필사](../../core-rules/transcribing-scrolls.md)해 시전해도 난이도는 18로 유지된다.
- 이 주문은 [비전 축전지](../../features/passive/arcane-battery.md)나 [자유 시전](../../features/illithid-powers/freecast.md) 같은 특성으로 무료로 시전하더라도 [긴 휴식](../../core-rules/resting.md)마다 한 번만 시전할 수 있다.
- 사거리가 30 m (100 ft)로, 게임에서 사거리가 가장 긴 주문이다.
