---
id: isspell-spell-flag
title_en: IsSpell (spell flag)
title_ko: IsSpell (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/IsSpell_(spell_flag)
source_revision: 449175
source_lastmod: '2026-11-24T05:30:55Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IsSpell (주문 플래그) (IsSpell (spell flag))

**IsSpell**은 행동을 정식 [주문](../spells.md)으로 정의하는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)다. 게임 내부적으로는 *모든* 행동에 "spell"(주문)이라는 용어를 쓴다. [주문 반격](../level-3/counterspell.md), [주문 저격수](../../features/passive/spell-sniper.md), [주문 저항](../../features/passive/spell-resistance.md) 등의 효과는 이 플래그로 주문과 그 밖의 행동을 구분한다.

## IsSpell이 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [절대자의 부적: 원조](../level-2/absolutes-talisman-aid.md) | 2레벨 주문 | 행동 | 자신 | - | 5 [치유](../../core-rules/healing.md)[원조](../../conditions/aid-condition.md) 적용 |
| [산성 분사](../level-0/acid-splash.md) | 소마법 | 행동 | 18 m (60 ft)2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [산성](../../core-rules/damage-types/acid.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 무효) |
| [번개 소환 발동](../level-3/activate-call-lightning.md) | 3레벨 주문 | 행동 | 18 m (60 ft)2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d10 [번개](../../core-rules/damage-types/lightning.md) |
| [마녀의 화살 발동](../level-0/activate-witch-bolt.md) | 소마법 | 행동 | 30 m (100 ft) | - | 1d12 [번개](../../core-rules/damage-types/lightning.md) |
| [원조](../level-2/aid.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 자신9 m (30 ft) (반경) | - | [원조](../../conditions/aid-condition.md) 적용 |
| [동물 친화](../level-1/animal-friendship.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [매혹](../../conditions/charmed.md) 적용 |
| [망자 조종 (발타자르)](../level-6/animate-dead-balthazar.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 22 m (73 ft) | - | [좀비](../../creatures/zombie-animate-dead.md) 소환 |
| [망자 조종 (게크 콜)](../level-4/animate-dead-gekh-coal.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 22 m (73 ft)8 m (27 ft) (반경) | - | [되살아난 시체](../../creatures/reanimated-corpse.md) 소환 |
| [망자 조종](../level-3/animate-dead.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 3 m (10 ft) | - |  |
| [망자 조종: 비행 구울](../level-5/animate-dead-flying-ghoul.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯 | 3 m (10 ft) | - | [비행 구울 (크리처)](../../creatures/flying-ghoul-creature.md) 소환 |
| [망자 조종: 비행 구울 떼](../level-6/animate-dead-flying-ghoul-flock.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 9 m (30 ft) | - | [비행 구울 (크리처)](../../creatures/flying-ghoul-creature.md) 소환 |
| [망자 조종: 구울](../level-5/animate-dead-ghoul.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯 | 3 m (10 ft) | - | [구울 (망자 조종)](../../creatures/ghoul-animate-dead.md) 소환 |
| [망자 조종: 구울 무리](../level-6/animate-dead-ghoul-pack.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 9 m (30 ft) | - | [구울 (망자 조종)](../../creatures/ghoul-animate-dead.md) 소환 |
| [망자 조종: 스켈레톤](../level-3/animate-dead-skeleton.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 3 m (10 ft) | - | [스켈레톤 (망자 조종)](../../creatures/skeleton-animate-dead.md) 소환 |
| [망자 조종: 스켈레톤 분대](../level-4/animate-dead-skeleton-squad.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 9 m (30 ft) | - | [스켈레톤 (망자 조종)](../../creatures/skeleton-animate-dead.md) 소환 |
| [망자 조종: 좀비](../level-3/animate-dead-zombie.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 3 m (10 ft) | - | [좀비 (망자 조종)](../../creatures/zombie-animate-dead.md) 소환 |
| [아라벨라의 그림자 얽힘](../level-1/arabellas-shadow-entangle.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [비전 치명타](../level-1/arcane-critical.md) | 1레벨 주문 | 추가 행동 + 1레벨 주문 슬롯 | 자신 | - | [비전 치명타](../../conditions/arcane-critical-condition.md) 적용 |
| [비전 관문](../level-6/arcane-gate.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 18 m (60 ft) | - |  |
| [비전 자물쇠](../level-2/arcane-lock.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | [비전 자물쇠](../../conditions/arcane-lock-condition.md) 적용 |
| [아가시스의 갑옷](../level-1/armour-of-agathys.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 자신 | - | 5 [냉기](../../core-rules/damage-types/cold.md) (근접 공격에 맞았을 때)[아가시스의 갑옷](../../conditions/armour-of-agathys-condition.md) 적용 |
| [하다르의 팔](../level-1/arms-of-hadar.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 자신3 m (10 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [사령](../../core-rules/damage-types/necrotic.md)[하다르의 팔](../../conditions/arms-of-hadar-condition.md) 적용 |
| [아스트랄 균열](../level-3/astral-rift.md) | 3레벨 주문 | 행동 | 9 m (30 ft) | - | [아스트랄 도관](../../conditions/astral-conduit.md) 적용 |
| [억압 (주문)](../level-1/bane-spell.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 9 m (30 ft) | [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | [억압](../../conditions/bane-condition.md) 적용 |
| [베인의 분노](../level-4/banes-wrath.md) | 4레벨 주문 | 행동 | 1.5 m (5 ft) | 근접 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 6d6 [정신](../../core-rules/damage-types/psychic.md)[공포](../../conditions/frightened.md) 적용 |
| [추방의 강타 (근접)](../level-5/banishing-smite-melee.md) | 5레벨 주문 | 행동 + 추가 행동 + 5레벨 주문 슬롯 | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 5d10 [역장](../../core-rules/damage-types/force.md)[추방](../../conditions/banished.md) 적용 |
| [추방의 강타 (원거리)](../level-5/banishing-smite-ranged.md) | 5레벨 주문 | 행동 + 추가 행동 + 5레벨 주문 슬롯 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 5d10 [역장](../../core-rules/damage-types/force.md)[추방](../../conditions/banished.md) 적용 |
| [추방](../level-4/banishment.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 18 m (60 ft) | [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | [추방](../../conditions/banished.md) 적용 |
| [나무껍질 피부](../level-2/barkskin.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | [나무껍질 피부](../../conditions/barkskin-condition.md) 적용 |
| [희망의 등불](../level-3/beacon-of-hope.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 자신9 m (30 ft) (반경) | - | [희망의 등불](../../conditions/beacon-of-hope-condition.md) 적용 |
| [곰의 인내력](../level-2/bears-endurance.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | [곰의 인내력](../../conditions/bears-endurance-condition.md) 적용 |
| [손짓하는 어둠](../level-4/beckoning-darkness.md) | 4레벨 주문 | 추가 행동 | 4 m (13 ft) | [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 [사령](../../core-rules/damage-types/necrotic.md) (턴마다)[손짓하는 어둠](../../conditions/beckoning-darkness-condition.md) 적용 |
| [현혹의 질책](../level-6/beguiling-rebuke.md) | 6레벨 주문 | - | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [현혹](../../conditions/beguiled.md) 적용 |
| [저주 부여](../level-3/bestow-curse.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [저주 부여: 추가 피해](../level-3/bestow-curse-additional-damage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d8 [사령](../../core-rules/damage-types/necrotic.md) (시전자의 공격마다)[저주: 추가 피해](../../conditions/cursed-additional-damage.md) 적용 |
| [저주 부여: 공격 불리점](../level-3/bestow-curse-attack-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 공격 불리점](../../conditions/cursed-attack-disadvantage.md) 적용 |
| [저주 부여: 매력 불리점](../level-3/bestow-curse-charisma-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 매력](../../conditions/cursed-charisma.md) 적용 |
| [저주 부여: 건강 불리점](../level-3/bestow-curse-constitution-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 건강](../../conditions/cursed-constitution.md) 적용 |
| [저주 부여: 민첩 불리점](../level-3/bestow-curse-dexterity-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 민첩](../../conditions/cursed-dexterity.md) 적용 |
| [저주 부여: 공포](../level-3/bestow-curse-dread.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 공포](../../conditions/cursed-dread.md) 적용 |
| [저주 부여: 지능 불리점](../level-3/bestow-curse-intelligence-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 지능](../../conditions/cursed-intelligence.md) 적용 |
| [저주 부여: 근력 불리점](../level-3/bestow-curse-strength-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 근력](../../conditions/cursed-strength.md) 적용 |
| [저주 부여: 지혜 불리점](../level-3/bestow-curse-wisdom-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 지혜](../../conditions/cursed-wisdom.md) 적용 |
| [칼날 방벽](../level-6/blade-barrier.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 18 m (60 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d10 [참격](../../core-rules/damage-types/slashing.md) |
| [칼날 보호](../level-0/blade-ward.md) | 소마법 | 행동 | 자신 | - | [칼날 보호](../../conditions/blade-ward-condition.md) 적용 |
| [축복](../level-1/bless.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 9 m (30 ft) | - | [축복](../../conditions/bless-condition.md) 적용 |
| [황폐](../level-4/blight.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 9 m (30 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d8 [사령](../../core-rules/damage-types/necrotic.md) (식물 상대로는 64 [사령](../../core-rules/damage-types/necrotic.md)) |
| [실명의 강타](../level-3/blinding-smite.md) | 3레벨 주문 | 행동 + 추가 행동 + 3레벨 주문 슬롯 | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 3d8 [광휘](../../core-rules/damage-types/radiant.md)[실명](../../conditions/blinded-blinding-smite.md) 적용 |
| [실명](../level-2/blindness.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 18 m (60 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | [실명](../../conditions/blindness-condition.md) 적용 |
| [점멸](../level-3/blink.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 자신 | - | [점멸](../../conditions/blink-condition.md) 및 [에테르계로 점멸함](../../conditions/blinked-to-the-ethereal-plane.md) 적용 |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22IsSpell%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
