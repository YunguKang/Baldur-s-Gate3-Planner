---
id: ice-knife
title_en: Ice Knife
title_ko: 얼음 칼
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Ice_Knife
source_revision: 419656
source_lastmod: '2026-11-28T13:23:49Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Actions with unspecified attack roll type
- Spells
- Level 1 Spells
- Conjuration spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Dexterity saving throws
- Actions
- Sources of Piercing damage
- Sources of Cold damage
- Spells that can be cast while silenced
uids:
- Projectile_IceKnife
- Projectile_IceKnife_2
- Projectile_IceKnife_3
- Projectile_IceKnife_4
- Projectile_IceKnife_5
- Projectile_IceKnife_6
- Projectile_MAG_IceKnife
- Projectile_MAG_IceKnife_MonkGloves
- Projectile_WYR_SmugglersCave_IceKnife_3
- Projectile_LOW_BhaalCultist_IceKnife
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 3~22': 1d10 Piercing + 2d6 Cold
  Details:
  - 'Attack Roll (On Miss: The shard of ice still explodes.)'
  - 'DEX Save (On Save: The damage from the explosion is negated)'
  - 'Range: 18 m (60 ft)'
  - 'AoE: 2 m (7 ft) Radius'
  - 'Creates Area: Ice'
---

# 얼음 칼 (Ice Knife)

> 이에 해당하는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크 주문은 [서리의 칼날](../../features/actions/blade-of-rime.md) 참조.

**얼음 칼**은 [1레벨 소환술 주문](../spells.md)이다. 시전자가 얼음 파편을 던질 수 있으며, 파편은 폭발하고 얼음 지면 효과를 남긴다.

## 설명

1d10 [관통](../../core-rules/damage-types/piercing.md) 피해를 주는 얼음 파편을 던진다. 파편은 폭발해 근처의 모두에게 2d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 준다. [얼음](../../core-rules/surfaces/ice.md) 지면 효과를 남긴다. 빗나가도 얼음 파편은 폭발한다.

이 주문은 [침묵](../../conditions/silenced.md) 상태에서도 시전할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 3~22**: 1d10 [관통](../../core-rules/damage-types/piercing.md)+ 2d6 [냉기](../../core-rules/damage-types/cold.md)
- **세부 정보**
  - [명중 굴림](../../core-rules/attacks.md) (빗나갈 시: 얼음 파편은 그래도 폭발한다.)
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) (내성 성공 시: 폭발 피해가 무효가 된다)
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 2 m (7 ft)
  - 범위 생성: 얼음

## 상위 레벨에서

[상위 시전](../spells.md): 이 주문을 더 높은 레벨로 시전하면 1레벨을 넘는 [주문 슬롯 레벨](../spells.md)마다 1d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 추가로 준다.

## 기술 정보

UID

`Projectile_IceKnife`

일반 1레벨 변형

`Projectile_IceKnife_2`

상위 시전 2레벨 변형

`Projectile_IceKnife_3`

상위 시전 3레벨 변형

`Projectile_IceKnife_4`

상위 시전 4레벨 변형

`Projectile_IceKnife_5`

상위 시전 5레벨 변형

`Projectile_IceKnife_6`

상위 시전 6레벨 변형

`Projectile_MAG_IceKnife`

서리 왕자를 통해 쓸 수 있는, 휴식마다 한 번 쓰는 변형

`Projectile_MAG_IceKnife_MonkGloves`

눈 덮인 수도원 장갑을 통해 쓸 수 있는, 휴식마다 한 번 쓰는 변형

`Projectile_WYR_SmugglersCave_IceKnife_3`

매력적인 레이섬이 쓰는 NPC 전용 변형

`Projectile_LOW_BhaalCultist_IceKnife`

바알의 기원자들이 쓰는 NPC 전용 변형

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 범위: 얼음

**[얼음](../../core-rules/surfaces/ice.md)**지속 시간: 2턴 효과 범위: 반경 2 m (7 ft) 험지 - [이동 속도](../../core-rules/resources.md)가 절반이 되며 크리처가 넘어짐 상태가 될 수 있다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 넘어짐 **[넘어짐](../../conditions/prone.md)**지속 시간: 1턴 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.<br>• 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 안에서 하면 [이점](../../core-rules/advantage.md)을 얻는다.<br>• 넘어짐 상태인 크리처가 일어나려면 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.<br>• 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.<br>• 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다. 상태: 험지 **[험지](../../conditions/difficult-terrain.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md) 절반

## 습득 방법

클래스:

- 클래스 레벨 1: [드루이드](../../classes/druid.md), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

특성으로 부여:

- [마법 입문자: 드루이드](../../features/passive/magic-initiate-druid.md)
- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [서리 왕자](../../equipment/amulets/frost-prince.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [눈 덮인 수도원 장갑](https://bg3.wiki/wiki/Snow-Dusted_Monastery_Gloves) (재충전: [긴 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [얼음 칼 두루마리](https://bg3.wiki/wiki/Scroll_of_Ice_Knife)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- [얼음](../../core-rules/surfaces/ice.md) 위의 크리처는 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 실패하면 [넘어짐](../../conditions/prone.md) 상태가 된다.
