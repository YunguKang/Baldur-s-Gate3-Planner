---
id: dip
title_en: Dip
title_ko: 담그기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Dip
source_revision: 383379
source_lastmod: '2026-11-28T13:21:52Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Bugs
- Common actions
uids:
- Target_Dip
properties:
  Cost: Bonus Action
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Dippable surface or Burning object'
---

# 담그기 (Dip)

**담그기**는 일반 [추가 행동](../../core-rules/resources.md)으로, 사용자가 무기를 [지면 효과](../../core-rules/surfaces/surfaces.md)에 담가 추가 피해를 주게 한다.

## 설명

무기를 지면 효과에 담가 지면 효과를 바꾸거나 무기를 강화합니다. 쌍수 무기를 들고 있다면 두 무기를 모두 담급니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 3 m (10 ft)
  - 대상: 담글 수 있는 지면 효과 또는 [연소](../../conditions/burning.md) 중인 물체

## 기술 정보

UID

`Target_Dip`

주문 플래그

[투명](../../spells/technical/invisible-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), [은신](../../spells/technical/stealth-spell-flag.md), TargetClosestEqualGroundSurface

## 상태: 불에 담금

**[불에 담금](../../conditions/dipped-in-fire.md)**

지속 시간: 3턴

- 무기가 추가로 1d4 [화염](../../core-rules/damage-types/fire.md) 피해를 준다.

## 상태: 독소 도포

**[독소 도포](../../conditions/coated-in-toxin.md)**

지속 시간: 10턴

- 대상은 [난이도](../../core-rules/dice-rolls.md) 11 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 자신의 다음 턴이 끝날 때 1d4 [독](../../core-rules/damage-types/poison.md) 피해를 받는다.

## 상태: 뱀 독 독소 도포

**[뱀 독 독소 도포](../../conditions/coated-in-serpent-venom-toxin.md)**

지속 시간: 10턴

- 대상은 [난이도](../../core-rules/dice-rolls.md) 13 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 자신의 다음 턴이 끝날 때 1d6 [독](../../core-rules/damage-types/poison.md) 피해를 받는다.

## 상태: 와이번 독소 도포

**[와이번 독소 도포](../../conditions/coated-in-wyvern-toxin.md)**

지속 시간: 10턴

- 대상은 [난이도](../../core-rules/dice-rolls.md) 15 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 자신의 다음 턴이 끝날 때 1d8 [독](../../core-rules/damage-types/poison.md) 피해를 받는다.

## 상태: 퍼플 웜 독소 도포

**[퍼플 웜 독소 도포](../../conditions/coated-in-purple-worm-toxin.md)**

지속 시간: 10턴

- 대상은 [난이도](../../core-rules/dice-rolls.md) 19 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 자신의 다음 턴이 끝날 때 1d10 [독](../../core-rules/damage-types/poison.md) 피해를 받는다.

## 비고

- 다음 지면 효과에 무기를 담글 수 있다.
  - [화염](../../core-rules/surfaces/fire-surface.md), [지옥불](../../core-rules/surfaces/hellfire.md), 또는 [연소](../../conditions/burning.md) 중인 물체나 크리처 - 3턴 동안 [불에 담금](../../conditions/dipped-in-fire.md)
  - [단순한 독소](../../core-rules/surfaces/simple-toxin-surface.md) - 10턴 동안 [독소 도포](../../conditions/coated-in-toxin.md)
  - [뱀 독](../../core-rules/surfaces/serpent-venom.md) - 10턴 동안 [뱀 독 독소 도포](../../conditions/coated-in-serpent-venom-toxin.md)
  - [와이번 독](../../core-rules/surfaces/wyvern-poison-surface.md) - 10턴 동안 [와이번 독소 도포](../../conditions/coated-in-wyvern-toxin.md)
  - [퍼플 웜 독](../../core-rules/surfaces/purple-worm-poison.md) - 10턴 동안 [퍼플 웜 독소 도포](../../conditions/coated-in-purple-worm-toxin.md)
  - [물](../../core-rules/surfaces/water-surface.md) - 기존 도포 효과를 씻어 낸다
- [전기가 흐르는 물](../../core-rules/surfaces/electrified-water.md)이나 [성스러운 불](../../core-rules/surfaces/holy-fire.md) 같은 그 밖의 지면 효과에는 담글 수 없다.
- 툴팁 설명에는 담그기 능력으로 "지면 효과를 바꿀" 수 있다고 적혀 있지만, 현재 구현된 어떤 지면 효과로도 그렇게 할 수는 없는 것으로 보인다.
- 담그기의 효과는 [도포제](../../items/consumables/coatings.md)와 비슷하며, 도포제와 상호 배타적이다.
- 일부 [도포제](../../items/consumables/coatings.md)는 땅에 던져 [지면 효과](../../core-rules/surfaces/surfaces.md)를 만들 수 있다. 이 지면 효과는 [긴 휴식](../../core-rules/resting.md)을 거쳐도 유지된다
  - 그 지면 효과에 무기를 담그면 해당 도포 효과를 얻는다.
- 무기는 횃불, 양초, 불타는 파티원을 포함해 [연소](../../conditions/burning.md) 상태인 어떤 물체에든 담글 수 있다. 캐릭터는 횃불 같은 불타는 물체를 들고 다니다가 담그기 직전에 땅에 떨어뜨릴 수 있다(행동이나 추가 행동을 소모하지 않는다).

## 버그

- 무기는 상위 시전하지 않은 [화염 구체](../../spells/level-2/flaming-sphere.md) 주문으로 만든 [화염 구체](../../creatures/flaming-sphere-creature.md)에*만* 담글 수 있다.
