---
id: addfalldamageonland-spell-flag
title_en: AddFallDamageOnLand (spell flag)
title_ko: AddFallDamageOnLand (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/AddFallDamageOnLand_(spell_flag)
source_revision: 279122
source_lastmod: '2026-11-26T18:32:52Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# AddFallDamageOnLand (주문 플래그) (AddFallDamageOnLand (spell flag))

**AddFallDamageOnLand**는 행동이 [낙하 피해](https://bg3.wiki/wiki/Fall_damage)를 일으킬 수 있는지를 결정하는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)다. 이 플래그가 설정되어 있으면, 충분한 높이를 수직으로 이동했을 때 낙하 피해 규칙에 따라 낙하 피해를 준다. 이 플래그는 대부분의 도약 능력과, 대상을 강제로 이동시키는 대부분의 행동에 설정되어 있다.

이 플래그가 없는 행동으로 일어난 이동은 강제 이동이든 아니든 낙하 피해를 일으키지 않는다. 이런 이동 능력의 예로는 [급강하 타격](../../features/actions/diving-strike.md)이나 모든 형태의 [비행](../../features/actions/fly-class-action.md)이 있다. 강제 이동 능력에는 이 플래그가 꽤 일관되게 적용되어 있지만, 다음과 같은 예외가 몇 가지 있다.

- [블랙홀](../../features/illithid-powers/black-hole.md)
- [물 채찍: 끌어당기기](../../features/actions/water-whip-pull.md)
- [폭풍의 격노](../../features/actions/storms-fury.md)
- [발톱 (오소리)](../../features/actions/claws-badger.md)
- [발톱 (아울베어)](../../features/actions/claws-owlbear.md)
- [산들바람 섬광](../../features/actions/zephyr-flash.md)
- [그랜드 슬램](../../features/actions/grand-slam.md)

이 행동들은 이 주문 플래그가 없어서, 대상을 난간 밖으로 밀거나 끌어당겨도 낙하 피해를 일으킬 수 *없다*.

낭떠러지의 동작은 이 플래그의 영향을 받지 않는다.

## AddFallDamageOnLand가 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [절대적인 힘](../../features/actions/absolute-power.md) | 무기 행동 | 행동[짧은 휴식](../../core-rules/resting.md) | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ [근력 수정치](../../core-rules/abilities/strength.md) [무기](../../equipment/weapons/weapons.md)+ 1d6 [역장](../../core-rules/damage-types/force.md) |
| [접착 채찍](../../features/actions/adhesive-whip.md) | 행동 | 추가 행동 | 15 m (50 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [넘어짐](../../conditions/prone.md) |
| [거미류 도약](../../features/actions/arachnid-jump.md) | 행동 | 추가 행동턴마다 | 18 m (60 ft) | - |  |
| [거인의 장화](../../features/actions/boot-of-the-giants.md) | 행동 | 추가 행동 | 1.5 m (5 ft) | - | 비무장 [타격](../../core-rules/damage-types/bludgeoning.md) |
| [잔혹한 도약](../../features/actions/brutal-leap.md) | 행동 | 추가 행동 + 이동 속도턴마다 | 9 m (30 ft)3 m (10 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [넘어짐](../../conditions/prone.md) |
| [황소 돌진](../../features/actions/bull-rush.md) | 행동 | 행동 + 이동 속도턴마다 | 9 m (30 ft) (직선) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [돌진 (미노타우로스)](../../features/actions/charge-minotaur.md) | 행동 | 행동 + 이동 속도턴마다 | 12 m (40 ft) (직선) | [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d8 + 4 [관통](../../core-rules/damage-types/piercing.md)적용: [넘어짐](../../conditions/prone.md) |
| [돌격자: 밀치기](../../features/actions/charger-shove.md) | 무기 행동 | 행동 + 추가 행동 | 9 m (30 ft) | - |  |
| [진탕 폭발](../../features/actions/concussive-burst.md) | 행동 | 행동턴마다 | 1.5 m (5 ft)8 m (27 ft) (원뿔) | [명중 굴림](../../core-rules/attacks.md) | 5d8 [천둥](../../core-rules/damage-types/thunder.md) |
| [폐위](../level-5/dethrone.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯[긴 휴식](../../core-rules/resting.md) | 30 m (100 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 10d6 + 20 [사령](../../core-rules/damage-types/necrotic.md) |
| [취중 들이마시기](../level-1/drunken-inhale.md) | 1레벨 주문 | 행동 | 자신5 m (17 ft) (원뿔) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d8 [독](../../core-rules/damage-types/poison.md)적용: [취함](../../conditions/drunk.md) |
| [섬뜩한 파동](../level-0/eldritch-blast.md) | 소마법 | 행동 | 18 m (60 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d10 [역장](../../core-rules/damage-types/force.md) |
| [강화 도약](../../features/actions/enhanced-jump.md) | 행동 | 추가 행동 + 이동 속도 | 13 m (43 ft) | - |  |
| [격분 던지기](../../features/actions/enraged-throw.md) | 행동 | 추가 행동 | 18 m (60 ft) | [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해적용: [넘어짐](../../conditions/prone.md) |
| [폭발 (화염주 통)](../../features/actions/explosion-firewine-barrel.md) | 행동 | - | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) |
| [폭발 (기름 통)](../../features/actions/explosion-oil-barrel.md) | 행동 | - | 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d6 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) |
| [폭발 (연기화약 통)](../../features/actions/explosion-smokepowder-barrel.md) | 행동 | - | 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d4 + 18 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) |
| [폭발 (연막가루 가방)](../../features/actions/explosion-smokepowder-satchel.md) | 행동 | - | 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d4 + 9 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) |
| [죽음의 손가락](../level-7/finger-of-death.md) | 7레벨 주문 | 행동턴마다 | 30 m (100 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 7d8 + 30 [사령](../../core-rules/damage-types/necrotic.md) |
| [네 천둥의 주먹](../../features/actions/fist-of-four-thunders.md) | 행동 | 행동 + 기 점수 2 | 5 m (17 ft) (정육면체) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 [천둥](../../core-rules/damage-types/thunder.md) |
| [끊기지 않는 대기의 주먹](../../features/actions/fist-of-unbroken-air.md) | 행동 | 행동 + 기 점수 2 | 9 m (30 ft) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d10 [타격](../../core-rules/damage-types/bludgeoning.md)적용: [넘어짐](../../conditions/prone.md) 및 [무술: 비무장 타격](../../conditions/martial-arts-unarmed-strike.md) |
| [연타: 밀어내기](../../features/actions/flurry-of-blows-push.md) | 행동 | 추가 행동 + 기 점수 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 비무장 [타격](../../core-rules/damage-types/bludgeoning.md)+ 비무장 [타격](../../core-rules/damage-types/bludgeoning.md) |
| [역장 터널](../../features/illithid-powers/force-tunnel.md) | 행동 | 행동[짧은 휴식](../../core-rules/resting.md) | 9 m (30 ft) (직선) | - |  |
| [강력한 던지기](../../features/actions/forceful-throw.md) | 행동 | 행동 | 18 m (60 ft)1 m (3 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d10 [타격](../../core-rules/damage-types/bludgeoning.md)적용: [넘어짐](../../conditions/prone.md) |
| [게일 (클래스 행동)](../../features/actions/gale-class-action.md) | 행동 | 행동 | 6 m (20 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [넘어짐](../../conditions/prone.md) |
| [들이받기 (미노타우로스)](../../features/actions/gore-minotaur.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d10 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [움켜쥐는 부속지](../../features/actions/grasping-appendage.md) | 행동 | 턴마다 | 18 m (60 ft) | - |  |
| [무덤의 반발](../level-1/grave-repulsion.md) | 1레벨 주문 | - | 1.5 m (5 ft)5 m (17 ft) (정육면체) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d8 [사령](../../core-rules/damage-types/necrotic.md) ([난이도](../../core-rules/dice-rolls.md) 15 [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 절반) |
| [돌풍](../level-2/gust-of-wind.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 자신12 m (40 ft) (직선) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [균형 상실](../../conditions/off-balance.md) |
| [갈고리 (클래스 행동)](../../features/actions/hook-class-action.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md)적용: [출혈](../../conditions/bleeding.md) |
| [무리의 일격](../level-4/hordestrike.md) | 4레벨 주문 | 턴마다 | 16 m (53 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d8 [역장](../../core-rules/damage-types/force.md)적용: [억압](../../conditions/bane-condition.md) |
| [임기응변 근접 무기 (추가 행동)](../../features/actions/improvised-melee-weapon-bonus-action.md) | 행동 | 추가 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 물체 [타격](../../core-rules/damage-types/bludgeoning.md)적용: [넘어짐](../../conditions/prone.md) |
| [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 물체 [타격](../../core-rules/damage-types/bludgeoning.md)적용: [넘어짐](../../conditions/prone.md) |
| [강철 결속 추격](../../features/actions/ironbound-pursuit.md) | 행동 | 행동 | 1.5 m (5 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d8 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md)적용: [넘어짐](../../conditions/prone.md) |
| [도약 (달리기)](../../features/actions/jump-running.md) | 행동 | 턴마다 | [도약](../../features/actions/jump.md) | - |  |
| [도약](../../features/actions/jump.md) | 행동 | 추가 행동 + 이동 속도 | 4.5 m (15 ft) | - |  |
| [기계식 던지기](../../features/actions/mechanical-throw.md) | 행동 | 추가 행동 | 18 m (60 ft) | [명중 굴림](../../core-rules/attacks.md) |  |
| [기동 검무 (근접)](../../features/actions/mobile-flourish-melee.md) | 무기 행동 | 행동 + 바드의 고양감 | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md)적용: [기동 기교 대상](../../conditions/mobile-flourish-target-condition.md) 및 [기동 검무](../../conditions/mobile-flourish.md) |
| [기동 검무 (원거리)](../../features/actions/mobile-flourish-ranged.md) | 무기 행동 | 행동 + 바드의 고양감 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md)적용: [기동 기교 대상](../../conditions/mobile-flourish-target-condition.md) 및 [기동 검무](../../conditions/mobile-flourish.md) |
| [영혼 뽑기](../../features/actions/pluck-soul.md) | 행동 | 행동 | 18 m (60 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 + 소환자의 매력 수정치 [사령](../../core-rules/damage-types/necrotic.md) |
| [원초의 쇄도](../../features/actions/primal-stampede.md) | 행동 | 행동 + 이동 속도 | 9 m (30 ft) (직선) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d4 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md)적용: [넘어짐](../../conditions/prone.md) |
| [사이오닉 끌어당기기](../../features/actions/psionic-pull.md) | 행동 | 추가 행동[짧은 휴식](../../core-rules/resting.md) | 18 m (60 ft) | - |  |
| [끌어당기는 거미줄](../level-0/pulling-web.md) | 소마법 | 행동 | 9 m (30 ft) | - | 1d6 [관통](../../core-rules/damage-types/piercing.md) |
| [밀치기 공격 (근접)](../../features/actions/pushing-attack-melee.md) | 무기 행동 | 행동 + 전투 우위 주사위 | 무기 | [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ [전투 우위 주사위](https://bg3.wiki/wiki/Battlemaster#Superiority_dice) |
| [밀치기 공격 (타이탄 시위 활)](../../features/actions/pushing-attack-titanstring-bow.md) | 무기 행동 | 행동[짧은 휴식](../../core-rules/resting.md) | 무기 | [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해 |
| [밀치기 공격 (원거리)](../../features/actions/pushing-attack-ranged.md) | 무기 행동 | 행동 + 전투 우위 주사위 | 무기 | [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ [전투 우위 주사위](https://bg3.wiki/wiki/Battlemaster#Superiority_dice) |
| [악인 재배치 (강철 감시자)](../../features/actions/reposition-malefactor-steel-watcher.md) | 행동 | 행동 | 14 m (47 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d8 [타격](../../core-rules/damage-types/bludgeoning.md) |
| [악인 재배치](../../features/actions/reposition-malefactor.md) | 무기 행동 | 행동 | 무기 | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해의 1/2 |
| [반발 (드로르 라즐린)](../../features/actions/repulsor-dror-ragzlin.md) | 행동 | 추가 행동턴마다 | 자신6 m (20 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [역장](../../core-rules/damage-types/force.md) |
| [반발 (일리시드 능력)](../../features/illithid-powers/repulsor-illithid-power.md) | 행동 | 행동[짧은 휴식](../../core-rules/resting.md) | 6 m (20 ft) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [역장](../../core-rules/damage-types/force.md) |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22AddFallDamageOnLand%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
