---
id: sorrowful-lash
title_en: Sorrowful Lash
title_ko: 슬픔의 채찍
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Sorrowful_Lash
source_revision: 428926
source_lastmod: '2026-11-28T13:24:21Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Cantrips
- Transmutation spells
- Melee spell attacks
- Bonus actions
- Sources of Piercing damage
- Actions that push or pull
uids:
- Target_MAG_ThornWhip_Sorrow
properties:
  Cost: Bonus Action
  'Damage: 1~4 + modifiers': 1d4 + Spellcasting modifier Piercing
  Details:
  - Melee Spell Attack Roll
  - 'Range: 9 m (30 ft)'
  - 'Pulls: 3 m (10 ft)'
  - 'Recharge: Per turn'
---

# 슬픔의 채찍 (Sorrowful Lash)

**슬픔의 채찍**은 [소마법 (변환술)](../spells.md)이다. 대상에게 피해를 주고 시전자 쪽으로 끌어당긴다. [가시 채찍](thorn-whip.md) 소마법과 본질적으로 같지만, [추가 행동](../../core-rules/resources.md)을 사용하고 기본 피해가 레벨에 따라 늘어나지 않는다.

## 설명

크리처를 자신 쪽으로 3 m (10 ft) 끌어당깁니다.

대상의 크기가 거대형이면 끌어당길 수 없습니다.

## 속성

- **비용**: [추가 행동](../../core-rules/resources.md)
- **피해: 1~4 + 수정치**: 1d4 + [주문 시전 수정치](../spells.md) [관통](../../core-rules/damage-types/piercing.md)
- **세부 정보**
  - 근접 주문 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 9 m (30 ft)
  - 끌어당김: 3 m (10 ft)
  - 재충전: 턴마다

## 기술 정보

UID

`Target_MAG_ThornWhip_Sorrow`

주문 플래그

[AddFallDamageOnLand](https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [Temporary](https://bg3.wiki/wiki/Temporary_(spell_flag))

## 습득 방법

아이템으로 부여:

- [슬픔](../../equipment/weapons/sorrow.md)

## 비고

- 슬픔의 채찍은 [무기 행동](https://bg3.wiki/wiki/Weapon_action)이 아니라 [소마법](../lists/list-of-cantrips.md)이므로, 명중 굴림과 피해는 근력이 아니라 캐릭터의 [아이템 주문 시전 능력치](https://bg3.wiki/wiki/Item_spellcasting_ability)에 따른다. 이는 [글레이브](../../equipment/other/glaives.md) [숙련](../../core-rules/proficiency.md)이 없는 캐릭터도 사용할 수 있다는 뜻이기도 하다.
- 게임에서 피해에 시전자의 *주문 시전 능력치 수정치*가 포함되는 유일한 소마법이다. 보통 이는 [고통의 파동](../../features/passive/agonising-blast.md)이나 [사교적인 시전자](../../features/passive/gregarious-caster.md) 같은 추가 지속 효과를 통해서만 가능하다.
- 사거리가 9 m (30 ft)이지만 이 소마법은 실제로는 근접 주문 명중 굴림을 사용한다. 따라서 시전자는 [가까운 거리에서 공격](https://bg3.wiki/wiki/Target_is_too_close)하거나 [위협받음](../../conditions/threatened.md) 상태일 때 [불리점](../../core-rules/advantage.md)을 받지 않는다. 또한 근접 공격에 발동하는 특성을 시전자 쪽(예: [죽음의 손길](https://bg3.wiki/wiki/Touch_of_Death))과 적 쪽(예: [방패 타격](https://bg3.wiki/wiki/Shield_Blow)) 모두에서 발동시킬 수 있다.
- 슬픔의 채찍의 주문 영창은 [가시 채찍](thorn-whip.md)과 같은 *Fragilo*로, 라틴어로 "부서지기 쉬운" 또는 "연약한"이라는 뜻이다.
