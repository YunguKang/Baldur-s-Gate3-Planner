---
id: vampire-bite
title_en: Vampire Bite
title_ko: 흡혈귀의 물기
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Vampire_Bite
source_revision: 403290
source_lastmod: '2026-11-28T13:23:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Bonus actions
- Sources of Piercing damage
- Bugs
- Unique actions
- Sources of healing
uids:
- Target_VampireBite_Astarion
properties:
  Cost: Bonus Action
  'Damage: 2~8': 2d4 Piercing (if Astarion is not Hiding)
  'Healing: 2~8': 2d4 Healing (if the target is alive and not Gale or Karlach)
  Details:
  - 'Melee: 1.5 m (5 ft)'
  - 'Targets: A creature that is not an undead, plant, elemental, ooze, construct, or Petrified'
  - 'Recharge: Short rest'
---

# 흡혈귀의 물기 (Vampire Bite)

**흡혈귀의 물기**는 [아스타리온](../../creatures/astarion.md)이 사용할 수 있는 고유 행동이다. 은신을 깨지 않고 사용할 수 있으며, 관통 피해를 주고, 아스타리온을 치유하고, 대상을 약화시키면서 아스타리온의 능력을 높인다.

- 오리진 아스타리온은 [프롤로그](../../quests/escape-the-nautiloid.md)를 마치고 해변에서 깨어난 뒤 흡혈귀의 물기 행동을 사용할 수 있게 된다.
- 동료 아스타리온은 뱀파이어라는 사실이 드러난 뒤 흡혈귀의 물기 행동을 사용할 수 있게 된다.

## 설명

살아 있는 크리처의 피를 빨아 [생명력](../../core-rules/hit-points.md)을 회복한다. 대상은 2d4 [관통](../../core-rules/damage-types/piercing.md) 피해를 받지만, 대상이 [수면](../../conditions/sleeping.md)*[참고: 버그]* 상태이거나 자신이 [숨기](../../conditions/hiding.md) 상태이면 피해를 받지 않는다.

대상이 [인간형](../../races/humanoid.md)이면 자신은 [해피](../../conditions/happy.md) 상태가 되고 대상은 [무혈](../../conditions/bloodless.md) 상태가 된다.

크리처를 물어도 은신이 깨지지 않는다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **피해: 2~8**: 2d4 [관통](../../core-rules/damage-types/piercing.md) (아스타리온이 숨기 상태가 아닐 때)
- **치유: 2~8**: 2d4 [치유](../../core-rules/healing.md) (대상이 살아 있고 게일이나 카를라크가 아닐 때)
- **세부 정보**
  - 근접: 1.5 m (5 ft)
  - 대상: [언데드](../../races/undead.md), [식물](../../races/plant.md), [원소](../../races/elemental.md), [점액](../../creatures/ooze.md), [구조물](../../creatures/construct.md), [석화](../../conditions/technical/petrified-status-group.md) 상태가 아닌 크리처
  - 재충전: [짧은 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`Target_VampireBite_Astarion`

주문 플래그

CannotTargetItems, CannotTargetTerrain, [IsHarmful](../../spells/technical/isharmful-spell-flag.md), [IsMelee](../../spells/technical/ismelee-spell-flag.md), [은신](../../spells/technical/stealth-spell-flag.md)

## 상태: 해피

**[해피](../../conditions/happy.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- [아스타리온](../../creatures/astarion.md)의 뱀파이어로서의 굶주림이 일시적으로 채워졌다. 모든 [명중 굴림](../../core-rules/attacks.md), [내성 굴림](../../core-rules/saving-throws.md), 대부분의 [능력 판정](../../core-rules/abilities.md)에 +1.

## 습득 방법

사용하는 크리처: [아스타리온](../../creatures/astarion.md)

## 비고

- 다음 크리처에게 이 행동을 사용하려 하면 아스타리온이 치유되지도 않고 해피 상태를 얻지도 못하며, 추가 효과가 발생한다.
  - 심장이 [두 번 강화](../passive/heart-ablaze.md)되기 전의 [카를라크](../../creatures/karlach.md) – 3턴 동안 [연소](../../conditions/burning.md)를 일으킨다
  - [게일](../../creatures/gale.md) 또는 [사망](../../conditions/dead.md) 상태의 크리처 – 3턴 동안 [중독](../../conditions/poisoned.md)을 일으킨다
- 다른 [오리진 캐릭터](../../character-creation/origins.md)의 고유 특성 및 능력과 비교하면, 흡혈귀의 물기는 전투 잠재력과 오래 지속되는 강화 효과가 두드러진다.
- 오리진 아스타리온이 자신의 상태를 미리 밝히지 않은 채 동료들 앞에서 이 행동을 사용하면, 동료들이 그가 뱀파이어라는 점을 추궁한다.
- 이 능력을 동료에게 사용하면 플레이어 캐릭터가 그 동료와 연애 중이 아닌 한 호감도를 조금 잃는다.[*확인 필요*]

## 버그

- 이 공격은 대상이 [수면](../../conditions/sleeping.md) 상태인지 확인할 때 잘못된 상태(`SLEEP`이 아닌 `SLEEPING`)를 사용한다. 그래서 아스타리온도 [숨기](../../conditions/hiding.md) 상태가 아닌 한, 수면 상태인 대상에게 피해를 주지 않는 처리가 올바르게 이루어지지 않는다.
