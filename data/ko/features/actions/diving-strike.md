---
id: diving-strike
title_en: Diving Strike
title_ko: 급강하 타격
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Diving_Strike
source_revision: 432442
source_lastmod: '2026-11-28T13:22:03Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Weapon actions
- Melee weapon attacks
- Actions
- Bugs
uids:
- Projectile_DivingStrike
properties:
  Cost: Action
  Damage: Normal weapon damage
  Details:
  - Melee Weapon Attack Roll
  - 'Range: Jump range'
  - 'Targets: A creature at least 1.5 m (5 ft) below'
---

# 급강하 타격 (Diving Strike)

**급강하 타격**은 [격노: 독수리의 심장](rage-eagle-heart.md)을 사용하는 동안에만 쓸 수 있는 [야생의 심장](../../classes/subclasses/wildheart.md) 바바리안 클래스 행동으로, 대상 위로 뛰어내려 피해를 주고 넘어뜨린다.

## 설명

아래에 있는 적에게 뛰어내려 일반 무기 피해를 주고 [넘어짐](../../conditions/prone.md) 상태로 만든다.

[낙하 피해](../../core-rules/falling-damage.md)를 받지 않는다. 대상보다 최소 1.5 m (5 ft) 위에 있어야 한다.

[격노 중](../../conditions/rage-condition.md)일 때만 사용할 수 있다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **피해**: 일반 무기 피해
- **세부 정보**
  - 근접 무기 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: [도약](jump.md) 거리
  - 대상: 최소 1.5 m (5 ft) 아래에 있는 크리처

## 기술 정보

UID

`Projectile_DivingStrike`

주문 플래그

CombatLogSetSingleLineRoll, [HasHighGroundRangeExtension](../../spells/technical/hashighgroundrangeextension-spell-flag.md), [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsJump](../../spells/technical/isjump-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: 2턴

- 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처를 향한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 이루어지면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어나려면 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자신의 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 습득 방법

클래스:

- 클래스 레벨 3: [야생의 심장](../../classes/subclasses/wildheart.md)

부여하는 주문:

- [격노: 독수리의 심장](rage-eagle-heart.md)

사용하는 크리처: [시브 달리아](../../creatures/shiv-dahlia.md)

## 비고

- [운동선수](../../feats/feats.md) 재주나 [도약 강화](../../spells/level-1/enhance-leap.md)처럼 도약 거리를 늘리는 효과는 급강하 타격에도 적용된다. 이러한 효과의 전체 목록은 [도약 거리 수정치 표](jump.md)를 참고한다.
- 이 공격은 [고지대](../../core-rules/high-ground-rules.md)의 명중 굴림 보너스를 받는다. 이 능력은 대상보다 1.5 m (5 ft) 높아야 하지만, 고지대 보너스는 그보다 조금 높은 2.5 m (8 ft)의 고도 차가 필요하다는 점에 유의한다.
- 평지에 있는 대상을 상대로 필요한 1.5 m (5 ft)의 높이 차를 얻으려면 [상자](../../disambiguation/crate.md) 두 개를 쌓으면 충분하다. 명중 굴림의 +2 고지대 보너스를 받기에도 충분하다.
- 급강하 타격은 [충격파](../passive/shockwave.md) 같은 특성에서 도약으로 취급된다.

## 버그

- 이 공격이 빗나간 뒤 그에 대응해 [무모한 공격](reckless-attack.md)이 발동하면 명중 굴림을 실제로 다시 굴리지 않으므로 여전히 항상 빗나간다. 다만 무모한 공격이 이미 활성화되어 있다면 명중 굴림은 예상대로 [이점](../../core-rules/advantage.md)을 받는다.
