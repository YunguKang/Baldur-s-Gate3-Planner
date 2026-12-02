---
id: hail-of-thorns
title_en: Hail of Thorns
title_ko: 가시 우박
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Hail_of_Thorns
source_revision: 444760
source_lastmod: '2026-11-28T13:21:57Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Dexterity saving throws
- Ranged weapon attacks
- Actions
- Bonus actions
- Sources of Piercing damage
- Bugs
uids:
- Projectile_HailOfThorns
properties:
  Cost: Action + Bonus Action + Level 1 Spell Slot
  'Damage: 1~10': Normal weapon damage + 1d10 Piercing (Dexterity Saving Throw to halve)
  Details:
  - 'Ranged Weapon Attack Roll (On Miss: Thorns still explode.)'
  - 'DEX Save (On Save: Targets still take half damage from the explosion.)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
---

# 가시 우박 (Hail of Thorns)

**가시 우박**은 [1레벨 소환술 주문](../spells.md)이다. 시전자가 원거리 공격을 하여 일반 무기 피해를 주고, 추가로 [관통](../../core-rules/damage-types/piercing.md) 피해를 주는 폭발을 일으킨다.

## 설명

가시 다발을 쏜다. 가시는 대상에게 무기 피해를 준 뒤 폭발한다. 폭발은 대상과 주변 크리처에게 추가로 1d10 [관통](../../core-rules/damage-types/piercing.md) 피해를 준다. 빗나가도 가시는 폭발한다. 내성 굴림에 성공해도 대상은 폭발 피해의 절반을 받는다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [추가 행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 1~10**: 일반 무기 피해+ 1d10 [관통](../../core-rules/damage-types/piercing.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 절반)
- **세부 정보**
  - 원거리 무기 [명중 굴림](../../core-rules/attacks.md) (빗나갈 시: 가시는 그래도 폭발한다.)
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 대상은 그래도 폭발 피해의 절반을 받는다.)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 2 m (7 ft)

## 상위 레벨에서

- 2레벨 이상으로 시전하면, 1레벨을 넘는 주문 슬롯 레벨마다 추가 효과 범위 피해가 1d10 [관통](../../core-rules/damage-types/piercing.md)씩 증가한다.

## 기술 정보

UID

`Projectile_HailOfThorns`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 2: [레인저](../../classes/ranger.md)

아이템으로 부여:

- [가시 우박 장갑](https://bg3.wiki/wiki/Gloves_of_Hail_of_Thorns) (재충전: [짧은 휴식](../../core-rules/resting.md))

## 비고

- 이 주문에는 굴림이 두 번 있다. 주 대상에게 무기 피해가 적용되는지 정하는 원거리 무기 명중 굴림과, 폭발 피해가 절반이 되는지 정하는 민첩 내성 굴림이다.
- 주문을 조준할 때 미리보기에 표시되는 명중 확률은 명중 굴림이 아니라 내성 굴림의 확률이다.
- 명중 굴림은 전투 기록에 나타나지 않지만, 명중하면 전투 기록에 두 번째 피해가 나타난다.
- 명중 굴림과 무기 피해가 있는데도, 가시 우박은 여러 상호작용에서 무기 공격으로 취급되지 않는다. 대표적인 것이 [추가 공격](../../features/passive/extra-attack.md)이다.

## 버그

- 이 능력의 주된 굴림은 무기 명중 굴림이 아니므로, 명중 굴림 유형을 확인하는 일부 추가 피해 원천은 툴팁에 추가 피해가 표시되는데도 적용되지 않는다. 다음이 해당한다.
  - [비전 시너지](../../conditions/arcane-synergy.md)
  - [궁술 장갑](https://bg3.wiki/wiki/Gloves_of_Archery)
  - [사냥꾼의 표식](hunters-mark.md)
  - [명사수: 전력](../../features/passive/sharpshooter-all-in.md)
  - [타이탄 시위 활](../../equipment/weapons/titanstring-bow.md)
- 대상이 처음 내성 굴림에 실패하면 명중 굴림은 항상 성공한다.
- 코드 오류 때문에, 상위 시전 선택지에서 가시 우박을 고를 때 UI가 현재 주문 슬롯 레벨을 강조 표시하지 못한다. 또한 각 선택지에 주문 슬롯 아이콘 대신 추가 행동 아이콘이 표시된다.
