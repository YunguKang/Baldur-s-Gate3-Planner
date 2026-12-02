---
id: grasping-vine
title_en: Grasping Vine
title_ko: 움켜쥐는 덩굴
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-4
source_url: https://bg3.wiki/wiki/Grasping_Vine
source_revision: 433663
source_lastmod: '2026-11-28T13:24:24Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 4 Spells
- Conjuration spells
- Bonus actions
- Bugs
- Summoning actions
uids:
- Target_GraspingVine
properties:
  Cost: Bonus Action + Level 4 Spell Slot
  Details:
  - 'Range: 9 m (30 ft)'
  - 'Creates Area: Twisting Vines'
---

# 움켜쥐는 덩굴 (Grasping Vine)

> 크리처에 관해서는 [움켜쥐는 덩굴 (크리처)](https://bg3.wiki/wiki/Grasping_Vine_(Creature)) 문서를 참고.

**움켜쥐는 덩굴**은 [4레벨 소환술 주문](../spells.md)이다. 주문시전자는 적을 자기 쪽으로 끌어당길 수 있는 [움켜쥐는 덩굴](https://bg3.wiki/wiki/Grasping_Vine_(Creature))을 소환할 수 있다.

## 설명

크리처를 자기 쪽으로 끌어당길 수 있는 거대한 덩굴을 소환합니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md) + [4레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 9 m (30 ft)
  - 범위 생성: 휘감는 덩굴

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 효과는 없다.

## 기술 정보

UID

`Target_GraspingVine`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 크리처: 움켜쥐는 덩굴 (크리처)

| [근력](../../core-rules/abilities/strength.md) **16** (+3) | [민첩](../../core-rules/abilities/dexterity.md) **16** (+3) | [건강](../../core-rules/abilities/constitution.md) **10** | [지능](../../core-rules/abilities/intelligence.md) **2** (-4) | [지혜](../../core-rules/abilities/wisdom.md) **2** (-4) | [매력](../../core-rules/abilities/charisma.md) **2** (-4) |
|---|---|---|---|---|---|
| 지속 시간 | 지속 시간 | 지속 시간 | 10턴 | 10턴 | 10턴 |
| 생명력 | 생명력 | 생명력 | 20 | 20 | 20 |
| 방어력 | 방어력 | 방어력 | 13 | 13 | 13 |
| 이동 속도 | 이동 속도 | 이동 속도 | 0 m (0 ft) | 0 m (0 ft) | 0 m (0 ft) |

- **[움켜쥐고 당기기](https://bg3.wiki/wiki/Grasping_Pull) (행동)**: 대상을 움켜쥐고 자기 쪽으로 9 m / 30 ft 끌어당깁니다. (재충전: 턴마다.)

## 범위: 휘감는 덩굴

**[휘감는 덩굴](https://bg3.wiki/wiki/Twisting_Vines)**지속 시간: 10턴효과 범위: 3 m (10 ft) 반경 험지 - 이동 속도가 절반이 되며 크리처가 얽힘 상태가 될 수 있다. 얽힘 상태인 크리처는 이동할 수 없다. 유형: [지면 효과](../../core-rules/areas.md) 상태: 얽힘 **[얽힘](../../conditions/entangled.md)**지속 시간: 1턴[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) ([주문 내성 난이도](../../core-rules/dice-rolls.md)) • 이동할 수 없다.<br>• 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 받고, 이 크리처의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다. 상태: 험지: 덩굴 **[험지: 덩굴](../../conditions/difficult-terrain-vines.md)**지속 시간: 지면 효과 위에 있는 동안 • [이동 속도](../../core-rules/resources.md)가 절반이 된다.

## 습득 방법

클래스:

- 클래스 레벨 7: [드루이드](../../classes/druid.md), [자연 권역](../../classes/subclasses/nature-domain.md) (권역 주문), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (숲 또는 늪)

## 비고

- 패치 8 이전에는 이 주문을 상위 시전할 때 [추가 행동](../../core-rules/resources.md)이 아니라 [행동](../../core-rules/resources.md)이 필요했다.

## 버그

- 움켜쥐는 덩굴에게는 이동 자원이 할당되어 있지 않지만 이동이 막혀 있지는 않다. 따라서 움켜쥐는 덩굴에게 이동을 부여하는 능력([영혼 낙인](https://bg3.wiki/wiki/Soul_Branding) 등)을 시전하면 덩굴이 자기 턴에 이동할 수 있다.
