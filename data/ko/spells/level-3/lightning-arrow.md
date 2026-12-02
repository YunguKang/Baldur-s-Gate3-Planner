---
id: lightning-arrow
title_en: Lightning Arrow
title_ko: 번개 화살
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-3
source_url: https://bg3.wiki/wiki/Lightning_Arrow
source_revision: 444656
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 3 Spells
- Transmutation spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Ranged spell attacks
- Actions
- Sources of Lightning damage
- Bugs
uids:
- Projectile_LightningArrow
properties:
  Cost: Action + Level 3 Spell Slot
  'Damage: 6~48': 4d8 Lightning (Primary target only) + 2d8 Lightning (Dexterity Saving Throw to halve)
  Details:
  - 'Ranged Spell Attack Roll (On Miss: The area of effect damage still applies)'
  - 'DEX Save (Spell save DC) (On Save: Targets still take half damage from the area of effect.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# 번개 화살 (Lightning Arrow)

> [번개의 화살](../../items/consumables/arrow-of-lightning.md)과 혼동하지 말 것

**번개 화살**은 [3레벨 변환술 주문](../spells.md)이다. 주문시전자가 명중 시 터지는 전기 화살을 쏘아 주변 크리처에게 추가 번개 피해를 줄 수 있게 해 준다.

## 설명

화살이 명중하면 작은 번개 줄기들이 대상에게서 주변 크리처들을 향해 뻗어 나갑니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [3레벨 주문 슬롯](../spells.md)
- **피해: 6~48**: 4d8 [번개](../../core-rules/damage-types/lightning.md) (주 대상만)+ 2d8 [번개](../../core-rules/damage-types/lightning.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 절반)
- **세부 정보**
  - 원거리 주문 [명중 굴림](../../core-rules/attacks.md) (빗나갈 시: 효과 범위 피해는 여전히 적용된다)
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 효과 범위에서 여전히 절반의 피해를 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 3 m (10 ft) 반경

## 상위 레벨에서

4레벨 이상으로 시전하면 3레벨을 넘는 주문 슬롯 레벨마다 주 화살 피해와 폭발 피해가 모두 1d8 [번개](../../core-rules/damage-types/lightning.md)만큼 증가한다.

## 기술 정보

UID

`Projectile_LightningArrow`

주문 플래그

[CanAreaDamageEvade](https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)), [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 9: [레인저](../../classes/ranger.md)

아이템으로 부여:

- [지옥불 엔진 석궁](../../equipment/weapons/hellfire-engine-crossbow.md) (재충전: [긴 휴식](../../core-rules/resting.md))

## 비고

- 이 주문에는 굴림이 두 번 관여한다. 주 대상에게 4d8 [번개](../../core-rules/damage-types/lightning.md) 피해가 적용되는지 정하는 주문 [명중 굴림](../../core-rules/attacks.md)과, 2d8 [번개](../../core-rules/damage-types/lightning.md) 폭발 피해가 절반이 되는지 정하는 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)이다.

## 버그

- 주문 대상을 지정할 때 미리보기에 표시되는 명중 확률은 명중 굴림이 아니라 내성 굴림의 확률이다.
- 대상이 처음 내성 굴림에 실패하면 명중 굴림은 항상 성공한다.
- 명중 굴림은 전투 기록에 표시되지 않는다. 공격자가 빗맞히면 주 피해인 4d8 [번개](../../core-rules/damage-types/lightning.md)가 왜 적용되지 않았는지 알 수 없다.
