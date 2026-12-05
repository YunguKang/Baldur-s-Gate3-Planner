---
id: relentless-lunge
title_en: Relentless Lunge
title_ko: 끈질긴 돌진
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Relentless_Lunge
source_revision: 316619
source_lastmod: '2026-11-28T13:27:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Strength saving throws
- Bonus actions
- Movement-expending actions
- Sources of Bludgeoning damage
- Bugs
- Slayer actions
uids:
- Projectile_TerrifyingLunge_Slayer
- Projectile_TerrifyingLunge_Slayer_10
properties:
  Cost: Bonus Action + 3 m (10 ft) Movement Speed
  'Damage: 2~12 + modifiers': 2d6 + Strength modifier Bludgeoning
  Details:
  - STR Save (Spell save DC)
  - 'Range: Jump range'
  - 'AoE: 5 m (17 ft) Radius'
  - 'Recharge: Per turn'
---

# 끈질긴 돌진 (Relentless Lunge)

**끈질긴 돌진**은 [학살자](../../creatures/slayer.md)만 쓸 수 있는 특수 클래스 행동이다. 학살자가 공중으로 뛰어올라 착지 지점의 적을 짓뭉갠다.

## 설명

유연하게 뛰어올라 적을 덮치며, 적을 [넘어짐](../../conditions/prone.md) 상태로 만들 수도 있습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + 3 m (10 ft) [이동 속도](../../core-rules/resources.md)
- **피해: 2~12 + 수정치**: 2d6 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md)
- **세부 정보**
  - [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))
  - 사거리: [도약](jump.md) 사거리
  - 효과 범위: 5 m (17 ft) 반경
  - 재충전: 턴마다

## 상위 레벨에서

10레벨에 피해가 4d6 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md)으로 바뀐다

## 기술 정보

UIDs

`Projectile_TerrifyingLunge_Slayer`

2d6 피해를 주는 기본 버전

`Projectile_TerrifyingLunge_Slayer_10`

4d6 피해를 주는 10레벨 강화 버전

주문 플래그

[IgnoreVisionBlock](../../spells/technical/ignorevisionblock-spell-flag.md), [IsAttack](../../spells/technical/isattack-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 2턴

[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md))

- 이동할 수 없고 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받습니다.
- 넘어짐 상태인 크리처를 3 m (10 ft) 이내에서 공격하면 그 공격에 [이점](../../core-rules/advantage.md)을 얻습니다.
- 넘어짐 상태인 크리처는 일어서는 데 [이동 속도](../../core-rules/resources.md)의 절반을 써야 합니다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝납니다.
- 크리처가 자기 턴에 넘어짐 상태가 되면 그 턴이 즉시 끝납니다.

## 습득 방법

사용하는 크리처: [학살자](../../creatures/slayer.md)

## 비고

- 사거리는 일반 [도약](jump.md)과 같으며, 도약 사거리에 적용되는 수정치는 모두 이 공격의 사거리에도 적용된다. 10레벨 전에는 사거리가 9.5 m (32 ft)이다(학살자의 근력 수정치가 +5이기 때문). 10레벨 이후에는 사거리가 11.5 m (38 ft)로 늘어난다(학살자의 근력 수정치가 +7이기 때문).
- 패치 6부터 이 공격으로 [성역](../../conditions/sanctuary-condition.md)을 깰 수 있다.

## 버그

- 학살자 행동의 [주문 내성 난이도](../../core-rules/dice-rolls.md)는 마지막으로 *첫* 레벨을 올린 클래스의 [주문 시전 능력치](../../spells/spells.md)를 쓰되, 능력치는 학살자의 것을 쓴다. 학살자는 정신 능력치가 낮아서 난이도가 매우 낮아진다. 구체적으로 파이터, 로그, 위저드, 클레릭, 드루이드, 몽크, 레인저는 학살자 형상에서 지능이나 지혜에 따른 주문 시전 수정치가 +0이고, 바바리안, 바드, 팔라딘, 소서러, 워락은 학살자 형상에서 매력에 따른 주문 시전 수정치가 -1이다.

- `AreaRadius`가 18 m (60 ft)로 잘못 설정되어 있어, 효과 범위 반경이 실제보다 훨씬 커 보인다.
