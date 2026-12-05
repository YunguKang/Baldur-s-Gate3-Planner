---
id: accursed-spectre-reaction
title_en: Accursed Spectre (reaction)
title_ko: 저주받은 유령 (반응)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Accursed_Spectre_(reaction)
source_revision: 448455
source_lastmod: '2026-11-24T05:42:48Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Reactions
- Patch 8 content
uids:
- Interrupt_AccursedSpecter
properties:
  Cost: Reaction
---

# 저주받은 유령 (반응) (Accursed Spectre (reaction))

> 참고: [저주받은 유령 (지속 효과 특성)](../passive/accursed-spectre-passive-feature.md)

**저주받은 유령**은 [헥스블레이드](../../classes/subclasses/the-hexblade.md) 워락에게 부여되는 반응으로, [헥스블레이드의 저주](../../conditions/hexblades-curse-condition.md)에 걸린 채 쓰러진 적에게서 유령을 일으킬 수 있게 해 준다.

## 설명

쓰러진 [저주](../../conditions/hexblades-curse-condition.md) 대상의 영혼에서 저주받은 유령을 일으켜 곁에서 싸우게 한다. 쓰러진 크리처의 크기에 따라 [허약한 유령](../../creatures/feeble-spectre.md), [평범한 유령](../../creatures/mundane-spectre.md), [원초의 유령](../../creatures/primordial-spectre.md) 중 무엇을 일으킬지가 정해진다.

[구조물](https://bg3.wiki/wiki/Constructs), [원소](../../races/elemental.md), [점액](../../creatures/ooze.md), [식물](../../races/plant.md), [언데드](../../races/undead.md)에게는 통하지 않는다.

## 속성

- **비용**: [반응](../../core-rules/resources.md)

## 기술 정보

UID

`Interrupt_AccursedSpecter`

인터럽트 컨텍스트

`OnCastHit`

활성화 컨텍스트

`OnStatusApplied`

## 크리처: 허약한 유령

| [근력](../../core-rules/abilities/strength.md) **11** | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **11** | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **11** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 17 | 17 | 17 |
| 방어력 | 방어력 | 방어력 | 12 | 12 | 12 |
| 크기 | 크기 | 크기 | 초소형 | 초소형 | 초소형 |

[초소형](https://bg3.wiki/wiki/Tiny) 또는 [소형](../../core-rules/creature-size.md) 크기의 시체에 사용하면 소환된다.

- **[영혼 뽑기](pluck-soul.md) (행동)**: 워락의 적을 최대 5 m (17 ft)까지 자신 쪽으로 끌어당긴다.

- **[바로 네 뒤에](right-behind-you.md) (반응)**: 소환자의 희생자 옆에 실체화한다.

## 크리처: 평범한 유령

| [근력](../../core-rules/abilities/strength.md) **13** (+1) | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **11** | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **11** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 31 | 31 | 31 |
| 방어력 | 방어력 | 방어력 | 14 | 14 | 14 |
| 크기 | 크기 | 크기 | 초소형 | 초소형 | 초소형 |

[중형](../../core-rules/creature-size.md) 크기의 시체에 사용하면 소환된다.

- **[영혼 포식](devour-soul.md) (행동)**: 워락의 적의 영혼을 삼키고, 준 피해의 절반만큼 워락을 치유한다.

- **[영혼 뽑기](pluck-soul.md) (행동)**: 워락의 적을 최대 5 m (17 ft)까지 자신 쪽으로 끌어당긴다.

- **[바로 네 뒤에](right-behind-you.md) (반응)**: 소환자의 희생자 옆에 실체화한다.

## 크리처: 원초의 유령

| [근력](../../core-rules/abilities/strength.md) **16** (+3) | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **11** | [지능](../../core-rules/abilities/intelligence.md) **10** | [지혜](../../core-rules/abilities/wisdom.md) **10** | [매력](../../core-rules/abilities/charisma.md) **11** |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 48 | 48 | 48 |
| 방어력 | 방어력 | 방어력 | 12 | 12 | 12 |
| 크기 | 크기 | 크기 | 초소형 | 초소형 | 초소형 |

[대형](https://bg3.wiki/wiki/Large), [거대형](https://bg3.wiki/wiki/Huge), [초대형](https://bg3.wiki/wiki/Gargantuan) 크기의 시체에 사용하면 소환된다.

- **[영혼 포식](devour-soul.md) (행동)**: 워락의 적의 영혼을 삼키고, 준 피해의 절반만큼 워락을 치유한다.

- **[영혼 강탈](seize-soul.md) (행동)**: 워락의 적을 최대 10 m / 33 ft까지 자신 쪽으로 끌어당긴다.

- **[영혼 수확](reap-soul.md) (행동)**: 주술이 깃든 낫 한 쌍을 뽑아 워락의 적을 갈기갈기 찢는다.

- **[바로 네 뒤에](right-behind-you.md) (반응)**: 소환자의 희생자 옆에 실체화한다.

## 습득 방법

특성으로 부여:

- [저주받은 유령](../passive/accursed-spectre-passive-feature.md)

## 비고

- 어디에도 적혀 있지 않지만, 유령은 소환자 레벨의 절반만큼 [임시 생명력](../../core-rules/hit-points.md)을 얻고 소환자의 매력 수정치만큼 추가 피해를 준다.
- 이 특성은 아군이든 적이든 소환된 크리처에게는 사용할 수 없다.
- 생명력이 0이 된 크리처를 되살리는 [죽음 방비](../../conditions/death-ward-condition.md) 같은 효과가 걸린 크리처에게도 사용할 수 없다. 해당 상태가 소모된 뒤에도 마찬가지다.
- 저주받은 유령은 일반적인 소환수가 아니다. 플레이어가 직접 조종할 수 없고 이동하지도 못한다. 다만 워락의 [주술 무기](../../conditions/hexed-weapon.md)에 맞은 크리처에게 순간이동할 수 있으며, [바로 네 뒤에](right-behind-you.md) 반응으로 즉시 공격한다. 이를 통해 유령을 어느 정도 간접적으로 조종할 수 있다.
- 유령 여럿을 동시에 소환할 수 있다. 다른 대부분의 소환 능력과 달리, 새 유령을 불러내도 기존 유령의 소환이 해제되지 않는다.
- 유령은 [어비스의 손짓](../../equipment/handwear/abyss-beckoners.md) 장갑의 [광기](../../conditions/madness.md) 효과에 면역이다.

## 버그

- 설명에는 적혀 있지 않지만, [언데드](../../races/undead.md)에게는 사용할 수 없다.
- [약자 도태](../illithid-powers/cull-the-weak.md)로 죽은 크리처는 이 반응을 발동시키지 않는다.
- 이 소환된 크리처의 `CharacterStats`에는 올바른 `DifficultyStatuses`가 설정되어 있지 않아서, 적대적 NPC인 것처럼 [탐험가 난이도](../../core-rules/difficulty.md) 수정치로 HP가 30% 줄어든다.
- 이 반응은 [별 형상](../passive/starry-form.md)의 영향을 받는 동안이나 [변장](../../spells/level-1/disguise-self.md) 중일 때는 사용할 수 없다.
