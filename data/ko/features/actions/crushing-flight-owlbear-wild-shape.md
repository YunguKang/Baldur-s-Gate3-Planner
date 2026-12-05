---
id: crushing-flight-owlbear-wild-shape
title_en: Crushing Flight (Owlbear Wild Shape)
title_ko: 짓누르는 비행 (아울베어 야생 변신)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Crushing_Flight_(Owlbear_Wild_Shape)
source_revision: 448928
source_lastmod: '2026-11-28T13:25:11Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Projectile_Jump_Owlbear_Wildshape_Lunge
properties:
  Cost: Bonus Action + 6 m (20 ft) Movement Speed
  'Damage: 2~16': 2d8 Bludgeoning
  Details:
  - 'STR Save (Spell save DC) (On Save: Target takes reduced damage [ See: Bugs ].)'
  - 'Range: 21 m (70 ft)'
  - 'AoE: 3 m (10 ft) Radius'
---

# 짓누르는 비행 (아울베어 야생 변신) (Crushing Flight (Owlbear Wild Shape))

> 이 문서는 야생 변신: 아울베어 형태에서 쓸 수 있는 버전을 다룬다. 아울베어 NPC가 쓰는 버전은 [짓누르는 비행](crushing-flight.md) 문서를 참고.

**짓누르는 비행**은 [야생 변신: 아울베어](wild-shape-owlbear.md) 형태에서 쓸 수 있는 클래스 행동이다. 아울베어는 이 능력으로 먼 거리를 단숨에 이동하며 적을 공격한다.

## 설명

대상에게 뛰어들어 물고 [넘어짐](../../conditions/prone.md) 상태로 만듭니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + 6 m (20 ft) [이동 속도](../../core-rules/resources.md)
- **피해: 2~16**: 2d8 [타격](../../core-rules/damage-types/bludgeoning.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) (내성 성공 시: 대상이 줄어든 피해를 받는다*[참고: 버그]*.)
  - 사거리: 21 m (70 ft)
  - 효과 범위: 3 m (10 ft) 반경

## 상위 레벨에서

- 4레벨에 이 공격은 1d4 [타격](../../core-rules/damage-types/bludgeoning.md) 피해를 추가로 준다.
- 8레벨에 이 추가 피해는 1d6 [타격](../../core-rules/damage-types/bludgeoning.md)이 된다.
- 12레벨에 이 추가 피해는 1d8 [타격](../../core-rules/damage-types/bludgeoning.md)이 된다.

## 기술 정보

UID

`Projectile_Jump_Owlbear_Wildshape_Lunge`

주문 플래그

CannotTargetItems, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md), [RangeIgnoreVerticalThreshold](../../spells/technical/rangeignoreverticalthreshold-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 1턴

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 습득 방법

사용하는 크리처: [갑옷 입은 아울베어](../../creatures/armoured-owlbear.md), [야생 변신: 아울베어](wild-shape-owlbear.md)

## 비고

- 이 행동에는 [넘어짐](../../conditions/prone.md)을 걸 수 있는 요소가 두 가지 따로 있으며 서로 겹친다. 각각 별도의 [주문 내성 난이도](../../core-rules/dice-rolls.md) [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md)을 하므로, 적은 둘 다 성공하지 못하면 넘어진다.
  - 첫째는 행동 자체에 들어 있는 넘어짐 효과로, 한 턴만 넘어짐을 건다. 전투 기록에는 "짓누르는 비행에 대한 내성 굴림."으로 표시된다.
  - 착지할 때 2차 폭발(`Projectile_Jump_Knockdown_AOE`)이 생긴다. 이 폭발은 두 턴 동안 넘어짐을 걸며 전투 기록에는 "...의 폭발에 대한 내성 굴림"으로 표시된다.
- 도약의 기본 사거리는 16 m (53 ft)이다. [근력](../../core-rules/abilities/strength.md)에 따라 늘어나며 일반 [도약](jump.md)과 같은 수정치의 혜택을 받는다. 아울베어의 근력 20에 다른 수정치가 없으면 사거리는 21 m (70 ft)이다.
- 아울베어는 착지할 때 [낙하 피해](https://bg3.wiki/wiki/Fall_damage)를 받지 않는다.
- 아울베어의 무게와 이동한 수직 거리에 따라 공격에 추가 피해가 더해진다. 피해 계산은 [던지기](throw.md)와 비슷하다. [확대](../../spells/level-2/enlarge.md)처럼 무게를 늘리는 효과는 피해를 늘리며, 더 높은 곳에서 떨어져도 피해가 늘어난다.

## 버그

- 내성 성공 시 절반의 피해((2d8 + 추가 피해)/2 [타격](../../core-rules/damage-types/bludgeoning.md))를 받아야 하지만, 대상은 대신 (1d8 + 추가 피해)/2 [타격](../../core-rules/damage-types/bludgeoning.md)을 받으며 이는 4분의 1 피해에 가깝다.
  - 이 피해는 공격자에게 [원시의 일격](../passive/primal-strike.md)이 있든 없든 항상 마법 피해로 들어간다.
