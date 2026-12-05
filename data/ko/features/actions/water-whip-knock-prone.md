---
id: water-whip-knock-prone
title_en: 'Water Whip: Knock Prone'
title_ko: '물 채찍: 넘어뜨리기'
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Water_Whip:_Knock_Prone
source_revision: 449401
source_lastmod: '2026-11-28T13:27:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Dexterity saving throws
- Actions which use weapon action DC
- Actions
- Ki actions
- Sources of Bludgeoning damage
- Bugs
uids:
- Target_WaterWhip_Prone
properties:
  Cost: Action + 2 Ki Points
  'Damage: 3~30': 3d10 Bludgeoning
  Details:
  - DEX Save (Weapon action DC)
  - 'Range: 9 m (30 ft)'
---

# 물 채찍: 넘어뜨리기 (Water Whip: Knock Prone)

**물 채찍: 넘어뜨리기**는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) 몽크가 대상에게 피해를 주고 넘어뜨릴 수 있게 하는 클래스 행동이다.

## 설명

물 채찍으로 대상을 [넘어짐](../../conditions/prone.md) 상태로 만든다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + 2 [기 점수](../other/ki-point.md)
- **피해: 3~30**: 3d10 [타격](../../core-rules/damage-types/bludgeoning.md)
- **세부 정보**
  - [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([무기 행동 난이도](../../core-rules/dice-rolls.md))
  - 사거리: 9 m (30 ft)

## 상위 레벨에서

9레벨에 [향상된 원소 시전](../passive/improved-elemental-casting.md)이 있으면 피해가 4d10 [타격](../../core-rules/damage-types/bludgeoning.md)으로 증가한다.

## 기술 정보

UID

`Target_WaterWhip_Prone`

주문 플래그

DisableBlood, [IsHarmful](../../spells/technical/isharmful-spell-flag.md)

## 상태: 넘어짐

**[넘어짐](../../conditions/prone.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) ([무기 행동 난이도](../../core-rules/dice-rolls.md))

- 이동하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없으며, [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처를 향한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 이루어지면 [이점](../../core-rules/advantage.md)을 받는다.
- 넘어짐 상태인 크리처는 일어나려면 [이동 속도](../../core-rules/resources.md)의 절반을 써야 한다.
- 넘어짐 상태가 되면 [집중](../../core-rules/concentration.md)이 즉시 끝난다.
- 크리처가 자신의 턴에 넘어짐 상태가 되면 그 턴은 즉시 끝난다.

## 상태: 무술: 비무장 타격

**[무술: 비무장 타격](../../conditions/martial-arts-unarmed-strike.md)**

지속 시간: 1턴

- 이번 턴에 [추가 행동](../../core-rules/resources.md)으로 비무장 공격을 할 수 있다.

## 습득 방법

이 주문은 다음 주문의 변형이다:<br>[물 채찍](water-whip.md)

## 비고

- 이 주문과 [넘어뜨리기 공격 (원거리)](trip-attack-ranged.md)는 무기한 넘어짐 효과를 주는 단 두 가지 출처다. 적은 이동 속도를 써서 [넘어짐](../../conditions/prone.md) 상태를 끝내고 일어날 수 있지만, 이동이 막혀 있으면(예: [올가미에 걸림](../../conditions/ensnared.md), [거미줄에 걸림](../../conditions/enwebbed.md), [공포](../../conditions/frightened.md)) 무기한 넘어진 채로 남는다.
- (비무장 명중 굴림을 사용하는) [불뱀의 송곳니](fangs-of-the-fire-snake.md)와 더불어, 지혜가 아닌 근력 또는 민첩에 따라 강해지는 사원소의 길 능력은 이것뿐이다.
- 무기 행동 난이도를 사용하므로 [전쟁대가의 건틀릿](../../equipment/handwear/gauntlets-of-the-warmaster.md)의 [고양된 전투 기법](../passive/heightened-manoeuvre.md)이 적용된다. 반대로 [거리낌 없는 쿠시고의 모자](../../equipment/headwear/hat-of-uninhibited-kushigo.md)의 [약점 드러내기](../passive/lay-bare-their-weakness.md) 같은 주문 내성 난이도 보너스는 적용되지 *않는다*.

## 버그

- 전투 기록에는 난이도 계산이 기본 난이도 + 지혜 수정치 + 숙련 보너스로 잘못 표시되지만, 실제 난이도는 여전히 캐릭터의 민첩 수정치와 근력 수정치 중 높은 쪽을 기준으로 한다.
