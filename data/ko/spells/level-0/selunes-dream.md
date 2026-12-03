---
id: selunes-dream
title_en: Selûne's Dream
title_ko: 셀루네의 꿈
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Selûne's_Dream
source_revision: 382808
source_lastmod: '2026-11-28T13:25:02Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Evocation spells
- Constitution saving throws
- Actions
- Sources of healing
uids:
- Target_GOB_CureWounds_SeluneAmulet
properties:
  Cost: Action
  'Healing: 1~8': 1d8 Healing
  Details:
  - CON Save (DC 10)
  - 'Melee: 1.5 m (5 ft)'
  - 'Recharge: Long rest'
---

# 셀루네의 꿈 (Selûne's Dream)

**셀루네의 꿈**은 [소마법 (방출술)](../spells.md)이다. 아군을 치유하지만 잠들게 할 수도 있다. **셀루네의 꿈**은 게임에서 [셀루네의 선택받은 자의 목걸이](../../equipment/amulets/amulet-of-selunes-chosen.md)가 부여하는, [긴 휴식](../../core-rules/resting.md)마다 한 번 쓸 수 있는 행동으로만 존재한다.

## 설명

접촉한 아군이 [생명력](../../core-rules/hit-points.md)을 1d8 회복하지만, [수면](../../conditions/sleeping.md) 상태에 빠질 수도 있습니다.

언데드와 구조물에게는 효과가 없습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **치유: 1~8**: 1d8 [치유](../../core-rules/healing.md)
- **세부 정보**
  - [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 10)
  - 근접: 1.5 m (5 ft)
  - 재충전: [긴 휴식](../../core-rules/resting.md)

## 기술 정보

UID

`Target_GOB_CureWounds_SeluneAmulet`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 수면

**[수면](../../conditions/sleeping.md)**

지속 시간: 2턴

[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) ([난이도](../../core-rules/dice-rolls.md) 10)

- 수면 상태인 크리처는 이동하거나 행동할 수 없다.
- 또한 [근력](../../core-rules/abilities/strength.md) 및 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)에 자동으로 실패한다.
- 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 공격자가 1.5 m (5 ft) 이내에 있으면 명중한 공격은 모두 [치명타](../../core-rules/critical-hit.md)가 된다.
- 피해를 받거나, [젖음](../../conditions/wet.md) 상태가 되거나, [돕기](../../features/actions/help.md)를 받거나, [밀쳐지면](../../features/actions/shove.md) 제거된다.

## 습득 방법

아이템으로 부여:

- [셀루네의 선택받은 자의 목걸이](../../equipment/amulets/amulet-of-selunes-chosen.md)
