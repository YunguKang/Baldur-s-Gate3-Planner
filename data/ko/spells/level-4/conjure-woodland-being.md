---
id: conjure-woodland-being
title_en: Conjure Woodland Being
title_ko: 숲의 존재 소환
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Conjure_Woodland_Being
source_revision: 328316
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Level 4 Spells
- Conjuration spells
- Actions
- Summoning actions
- Sources of Bludgeoning damage
- Sources of Piercing damage
uids:
- Target_ConjureWoodlandBeings
properties:
  Cost: Action + Level 4 Spell Slot
  Details: 'Range: 18 m (60 ft)'
---

# 숲의 존재 소환 (Conjure Woodland Being)

**숲의 존재 소환**은 [4레벨 소환술 주문](../spells.md)이다. 시전자와 함께 싸울 [드라이어드](https://bg3.wiki/wiki/Dryad_(Conjure_Woodland_Being))를 소환한다.

## 설명

함께 싸울 [드라이어드](../../creatures/dryad.md)를 소환합니다. 드라이어드는 [자연의 걸음](https://bg3.wiki/wiki/Nature's_Step)을 사용하고, 적에게 [얽힘](../level-1/entangle.md)을 걸고, 우드 워드를 [소환](https://bg3.wiki/wiki/Fallen_Lover)할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_ConjureWoodlandBeings`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 드라이어드 (숲의 존재 소환)

| [근력](../../core-rules/abilities/strength.md) **10** | [민첩](../../core-rules/abilities/dexterity.md) **14** (+2) | [건강](../../core-rules/abilities/constitution.md) **11** | [지능](../../core-rules/abilities/intelligence.md) **14** (+2) | [지혜](../../core-rules/abilities/wisdom.md) **15** (+2) | [매력](../../core-rules/abilities/charisma.md) **18** (+4) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | [긴 휴식](../../core-rules/resting.md) 전까지 | [긴 휴식](../../core-rules/resting.md) 전까지 | [긴 휴식](../../core-rules/resting.md) 전까지 |
| 생명력 | 생명력 | 생명력 | 22 | 22 | 22 |
| 방어력 | 방어력 | 방어력 | 13 | 13 | 13 |

- **[강화된 실레일리](https://bg3.wiki/wiki/Strengthened_Shillelagh) (추가 행동)**: [지팡이](../../equipment/weapons/quarterstaff.md)나 [곤봉](../../equipment/weapons/club.md)이 마법 무기가 된다. 4d8[타격](../../core-rules/damage-types/bludgeoning.md) 피해를 주고, [명중 굴림](../../core-rules/attacks.md)에 [주문 시전 능력치](../../core-rules/abilities.md)를 사용한다.

- **[얽힘](https://bg3.wiki/wiki/Entangle_(Dryad)) (행동)**: 덩굴 지면 효과를 만들어 크리처를 느리게 하고, [얽힘](https://bg3.wiki/wiki/Entangled_(Condition)) 상태로 만들 수 있다.

- **[쓰러진 연인](https://bg3.wiki/wiki/Fallen_Lover) (행동)**: 자신의 나무에 결속된 [우드 워드](../../creatures/wood-woad.md)를 소환해 함께 싸우게 한다. (재충전: [짧은 휴식](../../core-rules/resting.md).)

- **[가시 성장](../level-2/spike-growth.md) (행동)**: 땅의 일부를 단단한 가시로 바꾼다. 가시 위를 걷는 크리처는 1.5 m (5 ft) 이동할 때마다 2d4 [관통](../../core-rules/damage-types/piercing.md) 피해를 받는다. 가시는 [험지](../../conditions/difficult-terrain.md)이며, 크리처의 [이동 속도](../../core-rules/resources.md)를 절반으로 줄인다.

## 습득 방법

클래스:

- 클래스 레벨 7: [드루이드](../../classes/druid.md)

## 비고

- 드라이어드가 소환한 [우드 워드](../../creatures/wood-woad.md)는 드라이어드가 죽어도 그대로 남아 플레이어의 통제를 받는다.
- 시전자마다 이 주문을 하나만 활성화해 둘 수 있고, 드라이어드마다 소환된 [우드 워드](../../creatures/wood-woad.md)도 하나만 유지할 수 있다. 다시 시전하면 이전 것은 사라진다.
