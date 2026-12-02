---
id: elemental-retort
title_en: Elemental Retort
title_ko: 원소 반격
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-5
source_url: https://bg3.wiki/wiki/Elemental_Retort
source_revision: 418113
source_lastmod: '2026-11-28T13:25:45Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 5 Spells
- Evocation spells
- Dexterity saving throws
- Sources of Lightning damage
- Sources of Poison damage
- Sources of Fire damage
- Sources of Cold damage
- Bugs
uids:
- Target_LOW_RamazithsTower_Dummy
properties:
  Details:
  - 'DEX Save (Spell save DC) (On Save: Target still takes half damage)'
  - 'Range: 18 m (60 ft)'
---

# 원소 반격 (Elemental Retort)

> 이 클래스 행동을 발동시키는 지속 효과 특성/반응은 [원소 반격](https://bg3.wiki/wiki/Elemental_Retort_(passive_feature))을 참조.

**원소 반격**은 [5레벨 방출술 주문](../spells.md)이다. [로로아칸](../../creatures/lorroakan.md) 고유의 주문으로, 공격받았을 때 자신의 미르미돈들에게서 흡수한 원소 피해로 반격할 수 있게 해 준다. 로로아칸의 미르미돈 하나마다 이 주문에 3d8 피해가 더해지고, 주문을 시전할 [반응](../../core-rules/resources.md)이 하나씩 추가된다. 파티원은 배울 수 없다.

## 설명

피해를 받으면, 현재 [흡수](https://bg3.wiki/wiki/Elemental_Siphon) 중인 각 미르미돈의 원소 피해로 공격자를 강타해 반격할 수 있습니다.

## 속성

피해: 12~963d8 [번개](../../core-rules/damage-types/lightning.md) (공기 미르미돈이 살아 있을 때)+ 3d8 [독](../../core-rules/damage-types/poison.md) (대지 미르미돈이 살아 있을 때)+ 3d8 [화염](../../core-rules/damage-types/fire.md) (화염 미르미돈이 살아 있을 때)+ 3d8 [냉기](../../core-rules/damage-types/cold.md) (물의 미르미돈이 살아 있을 때)

- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상은 여전히 절반의 피해를 받는다)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_LOW_RamazithsTower_Dummy`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsEnemySpell](https://bg3.wiki/wiki/IsEnemySpell_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

사용하는 크리처: [로로아칸](../../creatures/lorroakan.md)

## 비고

- 최대 위력일 때 이 주문은 12d8 피해를 주고 라운드당 최대 5번까지 쓸 수 있어 파괴적일 수 있다. [전술가](../../core-rules/difficulty.md)에서는 로로아칸의 [원소 숙련자](../../feats/feats.md) 재주 때문에 저항까지 뚫는다.
- 미르미돈 하나를 죽이면 3d8 피해와 [반응](../../core-rules/resources.md) 하나가 사라진다.
- 미르미돈 넷을 모두 죽이면 이 주문은 완전히 무력화된다.
- 미르미돈을 죽이는 것 외에도, 일반적인 [반응 차단 상태](../../core-rules/actions.md) 중 어느 것으로든 이 주문을 막을 수 있다.
  - 반응 차단 상태를 거는 데 성공한 행동이 그 자체로 반드시 원소 반격을 발동시키는 것은 아니다.[*확인 필요*]

## 버그

- [침묵](../../conditions/silenced.md)은 로로아칸이 이 주문을 시전하는 것을 막지 못한다. 엄밀히는 음성 구성요소가 필요한데도 그렇다.
- 이 반응은 툴팁의 설명처럼 로로아칸에게 피해를 주는 행동뿐 아니라, 로로아칸을 대상으로 하는 모든 행동에 발동될 수 있다.
