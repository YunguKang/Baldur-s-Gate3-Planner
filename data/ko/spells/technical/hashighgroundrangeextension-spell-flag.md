---
id: hashighgroundrangeextension-spell-flag
title_en: HasHighGroundRangeExtension (spell flag)
title_ko: HasHighGroundRangeExtension (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)
source_revision: 339311
source_lastmod: '2026-11-30T07:14:42Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# HasHighGroundRangeExtension (주문 플래그) (HasHighGroundRangeExtension (spell flag))

> 참고: [고지대 규칙](../../core-rules/high-ground-rules.md)

**HasHighGroundRangeExtension**은 [주문 플래그](spell-flags.md)이다. 이 플래그가 있는 주문과 기타 행동은 더 낮은 고도를 대상으로 할 때 추가 사거리를 얻는다.

기본적으로 사거리 계산에는 공격자와 대상 사이의 수평 거리만 반영된다. 거리의 수직 성분은 고려하지 않는다. 그러나 이 주문 플래그가 있는 행동은 더 낮은 고도를 대상으로 할 때 그 수직 거리만큼 수평 사거리가 늘어난다. 예를 들어 9 m (30 ft) 아래에 있는 적을 상대로 [화염살](../level-0/fire-bolt.md)(사거리 18 m (60 ft))의 최대 수평 사거리는 27 m (90 ft)이다.

더 높은 고도에 있는 대상을 공격할 때 이에 대응하는 사거리 페널티는 없다.

## HasHighGroundRangeExtension이 있는 행동 목록

*이것은 발췌일 뿐이다. 전체 목록을 데이터베이스에서 조회하려면 로그인한 뒤 표 아래의 "모두 보기" 링크를 누른다.*

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [산성 분사](../level-0/acid-splash.md) | 소마법 | 행동 | 18 m (60 ft)2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [산성](../../core-rules/damage-types/acid.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 무효) |
| [마녀의 화살 발동](../level-0/activate-witch-bolt.md) | 소마법 | 행동 | 30 m (100 ft) | - | 1d12 [번개](../../core-rules/damage-types/lightning.md) |
| [연금술사의 불 (행동)](../../features/actions/alchemists-fire-action.md) | 행동 | 추가 행동 | 30 m (100 ft) | - | 1d4 [화염](../../core-rules/damage-types/fire.md)적용: [연소](../../conditions/burning.md) |
| [동물 친화](../level-1/animal-friendship.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [매혹](../../conditions/charmed.md) |
| [거미류 도약](../../features/actions/arachnid-jump.md) | 행동 | 추가 행동턴마다 | 18 m (60 ft) | - |  |
| [비전 관문](../level-6/arcane-gate.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 18 m (60 ft) | - |  |
| [비전 사격: 추방의 화살](../../features/actions/arcane-shot-banishing-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해적용: [추방](../../conditions/banished.md) |
| [비전 사격: 현혹의 화살](../../features/actions/arcane-shot-beguiling-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md)적용: [매혹](../../conditions/charmed.md) |
| [비전 사격: 폭발의 화살](../../features/actions/arcane-shot-bursting-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기5 m (17 ft) (반경) | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 2d6 [역장](../../core-rules/damage-types/force.md) |
| [비전 사격: 약화의 화살](../../features/actions/arcane-shot-enfeebling-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [사령](../../core-rules/damage-types/necrotic.md)적용: [허약](../../conditions/feeble.md) |
| [비전 사격: 붙잡는 화살](../../features/actions/arcane-shot-grasping-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [독](../../core-rules/damage-types/poison.md)+ 2d6 [참격](../../core-rules/damage-types/slashing.md) (이동 시 턴마다)적용: [붙잡는 화살: 얽힘](../../conditions/grasping-arrow-entangled.md) |
| [비전 사격: 관통의 화살](../../features/actions/arcane-shot-piercing-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 자신10 m (33 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md) |
| [비전 사격: 추적의 화살](../../features/actions/arcane-shot-seeking-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [역장](../../core-rules/damage-types/force.md)적용: [요정불](../../conditions/faerie-fire-condition.md) |
| [비전 사격: 그림자 화살](../../features/actions/arcane-shot-shadow-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md)적용: [실명](../../conditions/blinded.md) |
| [궁수의 눈](../../features/actions/archers-eye.md) | 무기 행동 | 행동 | 18 m (60 ft) | [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해 |
| [얼음 화살 (함정)](../../features/actions/arrow-of-ice-trap.md) | 행동 | - | 18 m (60 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d4 [냉기](../../core-rules/damage-types/cold.md) |
| [추방의 강타 (원거리)](../level-5/banishing-smite-ranged.md) | 5레벨 주문 | 행동 + 추가 행동 + 5레벨 주문 슬롯 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 5d10 [역장](../../core-rules/damage-types/force.md)적용: [추방](../../conditions/banished.md) |
| [행운 비틀기](../../features/actions/bend-luck.md) | 행동 | 마술 점수 2 | 18 m (60 ft) | - |  |
| [행운 비틀기: 능력 판정 보너스](../../features/actions/bend-luck-ability-check-bonus.md) | 행동 | 마술 점수 2 | 18 m (60 ft) | - | 적용: [행운 비틀기: 능력 판정 보너스](../../conditions/bend-luck-ability-check-bonus-condition.md) |
| [행운 비틀기: 능력 판정 페널티](../../features/actions/bend-luck-ability-check-penalty.md) | 행동 | 마술 점수 2 | 18 m (60 ft) | - | 적용: [행운 비틀기: 능력 판정 페널티](../../conditions/bend-luck-ability-check-penalty-condition.md) |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22HasHighGroundRangeExtension%22&order_by=name&format=template&offset=20&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)

## HasHighGroundRangeExtension이 없는 원거리 행동 목록

대부분의 원거리 행동에 이 플래그가 있으므로, 예외 목록이 더 유용할 수 있다.

*이것은 발췌일 뿐이다. 전체 목록을 데이터베이스에서 조회하려면 로그인한 뒤 표 아래의 "모두 보기" 링크를 누른다.*

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [적 배척](../../features/actions/abjure-enemy.md) | 행동 | 행동 + 맹세 변환 충전 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [적 배척: 공포](../../conditions/abjure-enemy-frightened.md) 및 [적 배척: 감속](../../conditions/abjure-enemy-slow.md) |
| [지능 흡수](../../features/illithid-powers/absorb-intellect.md) | 행동 | 행동[짧은 휴식](../../core-rules/resting.md) | 9 m (30 ft) | [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d8 [치유](../../core-rules/healing.md) (처음 적용 시)+ 2d8 [치유](../../core-rules/healing.md) (1턴 후)+ 3d8 [치유](../../core-rules/healing.md) (2턴 후)+ 4d8 [치유](../../core-rules/healing.md) (3턴 후)적용: [흡수한 지능](../../conditions/absorbed-intellect-stage-1.md) |
| [산성 환각](../../features/actions/acid-hallucination.md) | 행동 | 추가 행동 | 8 m (27 ft) | - | 소환: [산성 환각 (크리처)](../../creatures/acid-hallucination-creature.md) |
| [번개 소환 발동](../level-3/activate-call-lightning.md) | 3레벨 주문 | 행동 | 18 m (60 ft)2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d10 [번개](../../core-rules/damage-types/lightning.md) |
| [접착 채찍](../../features/actions/adhesive-whip.md) | 행동 | 추가 행동 | 15 m (50 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [넘어짐](../../conditions/prone.md) |
| [절대자의 보호막](../level-9/aegis-of-the-absolute.md) | 9레벨 주문 | 턴마다 | 18 m (60 ft) | - | 적용: [절대자의 보호막](../../conditions/aegis-of-the-absolute-condition.md) |
| [하루에 사과 하나](../../features/actions/an-apple-a-day.md) | 행동 | 행동 | 18 m (60 ft) | - | 소환: [이상한 황소](../../creatures/strange-ox.md) |
| [망자 조종 (발타자르)](../level-6/animate-dead-balthazar.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 22 m (73 ft) | - | 소환: [좀비](../../creatures/zombie-animate-dead.md) |
| [망자 조종 (게크 콜)](../level-4/animate-dead-gekh-coal.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 22 m (73 ft)8 m (27 ft) (반경) | - | 소환: [되살아난 시체](../../creatures/reanimated-corpse.md) |
| [망자 조종: 비행 구울 떼](../level-6/animate-dead-flying-ghoul-flock.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [비행 구울 (크리처)](../../creatures/flying-ghoul-creature.md) |
| [망자 조종: 구울 무리](../level-6/animate-dead-ghoul-pack.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [구울 (망자 조종)](../../creatures/ghoul-animate-dead.md) |
| [망자 조종: 스켈레톤 분대](../level-4/animate-dead-skeleton-squad.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [스켈레톤 (망자 조종)](../../creatures/skeleton-animate-dead.md) |
| [망자 조종: 좀비 대대](../level-4/animate-dead-zombie-battalion.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [좀비 (망자 조종)](../../creatures/zombie-animate-dead.md) |
| [거미류 강제](../../features/actions/arachnid-compulsion.md) | 행동 | 추가 행동 | 10 m (33 ft) | - |  |
| [아스트랄 균열](../level-3/astral-rift.md) | 3레벨 주문 | 행동 | 9 m (30 ft) | - | 적용: [아스트랄 도관](../../conditions/astral-conduit.md) |
| [아스트랄 걸음](../../features/actions/astral-step.md) | 행동 | 추가 행동 | 18 m (60 ft) | - |  |
| [증강된 노예의 방패](../../features/illithid-powers/augmented-shield-of-thralls.md) | 행동 | 행동 | 9 m (30 ft) | - | 적용: [불안정한 방패](../../conditions/volatile-shield.md) 및 [기절](../../conditions/stunned.md) |
| [흉조](../../features/actions/bad-omen.md) | 행동 | 행동턴마다 | 9 m (30 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 [관통](../../core-rules/damage-types/piercing.md)적용: [다이어 레이븐의 저주](../../conditions/curse-of-the-dire-raven.md) |
| [달의 여인의 향유](../../features/actions/balm-of-the-moonmaiden.md) | 행동 | 행동 | 24 m (80 ft) | - | 14d6 [치유](../../core-rules/healing.md) (대상마다) |
| [억압 (주문)](../level-1/bane-spell.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 9 m (30 ft) | [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [억압](../../conditions/bane-condition.md) |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=%28NOT+spell_flags+HOLDS+%22HasHighGroundRangeExtension%22%29+AND+NOT+%28%0Afeature_range+%3D+%22melee%22%0AOR+feature_range+%3D+%22ranged%22%0AOR+feature_range+%3D+%22weapon%22%0AOR+feature_range+%3D+%22self%22%0A%29+AND+feature_range+%3E%3D+6&order_by=name&format=template&offset=20&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
