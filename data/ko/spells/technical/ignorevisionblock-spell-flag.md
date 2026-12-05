---
id: ignorevisionblock-spell-flag
title_en: IgnoreVisionBlock (spell flag)
title_ko: IgnoreVisionBlock (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/IgnoreVisionBlock_(spell_flag)
source_revision: 288001
source_lastmod: '2026-11-26T21:35:35Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IgnoreVisionBlock (주문 플래그) (IgnoreVisionBlock (spell flag))

**IgnoreVisionBlock**은 행동이 보이지 않는 위치나 크리처를 대상으로 삼을 수 있는지를 결정하는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)다. 보통 행동은 [어둠](../../core-rules/surfaces/darkness-cloud.md)이나 [안개](../../core-rules/surfaces/fog.md) 구름 안에 숨겨진 것을 대상으로 삼을 수 없지만, 이 플래그가 있는 행동은 가능하다. 예를 들어 [도약](../../features/actions/jump.md)은 `IgnoreVisionBlock` 플래그가 있으므로 어둠 구름 안팎으로 도약할 수 있지만, [안개 걸음](../level-2/misty-step.md)은 이 플래그가 없으므로 같은 일을 할 수 없다.

이 플래그가 있는 행동은 [실명](../../conditions/blinded.md)으로 인한 일반적인 사거리 감소의 영향도 받지 않는다.

## IgnoreVisionBlock 플래그가 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [마녀의 화살 발동](../level-0/activate-witch-bolt.md) | 소마법 | 행동 | 30 m (100 ft) | - | 1d12 [번개](../../core-rules/damage-types/lightning.md) |
| [절대자의 보호막](../level-9/aegis-of-the-absolute.md) | 9레벨 주문 | 턴마다 | 18 m (60 ft) | - | [절대자의 보호막](../../conditions/aegis-of-the-absolute-condition.md) 적용 |
| [하루에 사과 하나](../../features/actions/an-apple-a-day.md) | 행동 | 행동 | 18 m (60 ft) | - | [이상한 황소](../../creatures/strange-ox.md) 소환 |
| [거미류 강제](../../features/actions/arachnid-compulsion.md) | 행동 | 추가 행동 | 10 m (33 ft) | - |  |
| [거미류 도약](../../features/actions/arachnid-jump.md) | 행동 | 추가 행동 턴마다 | 18 m (60 ft) | - |  |
| [달의 여인의 향유](../../features/actions/balm-of-the-moonmaiden.md) | 행동 | 행동 | 24 m (80 ft) | - | 14d6 [치유](../../core-rules/healing.md) (대상마다) |
| [전투 태세 아울베어](../../features/actions/battle-ready-owlbear.md) | 행동 | 행동 | 18 m (60 ft) | - | [갑옷 입은 아울베어](../../creatures/armoured-owlbear.md) 소환 |
| [검은 주먹 집행자](../../features/actions/black-fist-enforcers.md) | 행동 | 행동 | 18 m (60 ft) | - | [슬릭 이나트라](../../creatures/slick-inatra.md) 및 [물고기 미끼 아르노](../../creatures/fishbait-arno.md) 소환 |
| [검의 노래 절정](../../features/actions/bladesong-climax.md) | 행동 | 추가 행동 + 이동 속도 | 9 m (30 ft) 3 m (10 ft) (반경) | [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [역장](../../core-rules/damage-types/force.md)+ 1d6 [역장](../../core-rules/damage-types/force.md) (검의 노래 피해 충전마다) 1d6 [치유](../../core-rules/healing.md)+ 1d6 [치유](../../core-rules/healing.md) (검의 노래 치유 충전마다) |
| [저지 불가의 은혜](../../features/actions/boon-of-the-unstoppable.md) | 행동 | - | 50 m (167 ft) | - | [저지 불가](../../conditions/unstoppable.md) 적용 |
| [잔혹한 도약](../../features/actions/brutal-leap.md) | 행동 | 추가 행동 + 이동 속도 턴마다 | 9 m (30 ft) 3 m (10 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | [넘어짐](../../conditions/prone.md) 적용 |
| [저주받은 자들의 부름](../../features/actions/call-of-the-damned.md) | 행동 | 행동 턴마다 | 50 m (167 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d10 + [주문 시전 수정치](../spells.md) [사령](../../core-rules/damage-types/necrotic.md) |
| [짓누르는 비행](../../features/actions/crushing-flight.md) | 행동 | 추가 행동 + 이동 속도 턴마다 | 21 m (70 ft) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | [넘어짐](../../conditions/prone.md) 적용 |
| [짓누르는 비행 (아울베어 야생 변신)](../../features/actions/crushing-flight-owlbear-wild-shape.md) | 행동 | 추가 행동 + 이동 속도 | 21 m (70 ft) 3 m (10 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 [타격](../../core-rules/damage-types/bludgeoning.md) [넘어짐](../../conditions/prone.md) 적용 |
| [어둠의 흐름](../../features/actions/dark-currents.md) | 행동 | 이동 속도 턴마다 | 8 m (27 ft) | - |  |
| [치명적인 도약](../../features/actions/deadly-leap.md) | 행동 | 이동 속도 턴마다 | 18 m (60 ft) 4 m (13 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 + 4 [타격](../../core-rules/damage-types/bludgeoning.md)+ 3d6 + 4 [참격](../../core-rules/damage-types/slashing.md) [넘어짐](../../conditions/prone.md) 적용 |
| [강화 도약](../../features/actions/enhanced-jump.md) | 행동 | 추가 행동 + 이동 속도 | 13 m (43 ft) | - |  |
| [격분 던지기](../../features/actions/enraged-throw.md) | 행동 | 추가 행동 | 18 m (60 ft) | [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해 [넘어짐](../../conditions/prone.md) 적용 |
| [에테르체 도약](../../features/actions/ethereal-jaunt.md) | 행동 | 추가 행동 턴마다 | 22 m (73 ft) | - |  |
| [플로릭의 부대](../../features/actions/florricks-cohort.md) | 행동 | 행동 | 18 m (60 ft) | - | [주먹단 공격병](../../creatures/fist-attacker.md) 및 [주먹단 방어병](../../creatures/fist-defender.md) 소환 |
| [비행 (일리시드 능력)](../../features/illithid-powers/fly-illithid-power.md) | 행동 | 이동 속도 (절반 비용) | 18 m (60 ft) | - |  |
| [비행 (영체 무기)](../../features/actions/fly-spiritual-weapon.md) | 행동 | 이동 속도 | 6 m (20 ft) | - |  |
| [비행 (하피)](../../features/actions/fly-harpy.md) | 행동 | 이동 속도 턴마다 | 18 m (60 ft) | - |  |
| [비행 (드래곤)](../../features/actions/fly-dragons.md) | 행동 | 추가 행동 턴마다 | 30 m (100 ft) 4 m (13 ft) (반경) | - |  |
| [비행 (별 형상)](../../features/actions/fly-starry-form.md) | 행동 | 이동 속도 (절반 비용) 턴마다 | 6 m (20 ft) | - |  |
| [비행 (클래스 행동)](../../features/actions/fly-class-action.md) | 행동 | 이동 속도 (절반 비용) | 18 m (60 ft) | - |  |
| [비행 (다이어 레이븐 동료)](../../features/actions/fly-dire-raven-companion.md) | 행동 | 이동 속도 | 18 m (60 ft) 3 m (10 ft) (반경) | - |  |
| [강력한 던지기](../../features/actions/forceful-throw.md) | 행동 | 행동 | 18 m (60 ft) 1 m (3 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d10 [타격](../../core-rules/damage-types/bludgeoning.md) [넘어짐](../../conditions/prone.md) 적용 |
| [무시무시한 존재감](../../features/actions/frightful-presence.md) | 행동 | 행동 턴마다 | 자신 16 m (53 ft) (반경) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [힘 모으기](../../features/actions/gather-power.md) | 행동 | 행동 턴마다 | 30 m (100 ft) | - | [에너지 비축 중](../../conditions/hoarding-energy.md) 및 [안수르의 분노](../../conditions/ansurs-ire.md) 적용 |
| [곤드인 강철 감시자](../../features/actions/gondian-steel-watcher.md) | 행동 | 행동 | 18 m (60 ft) | - | [강철 감시자 (크리처)](../../creatures/steel-watcher-creature.md) 소환 |
| [움켜쥐는 부속지](../../features/actions/grasping-appendage.md) | 행동 | 턴마다 | 18 m (60 ft) | - |  |
| [길드마스터 킨의 해결사들](../../features/actions/guildmaster-keenes-fixers.md) | 행동 | 행동 | 18 m (60 ft) | - | [레이디 크루프](../../creatures/lady-croup.md) 및 [레이디 록조](../../creatures/lady-lockjaw.md) 소환 |
| [구르족 사냥 감시인](../../features/actions/gur-huntwardens.md) | 행동 | 행동 | 18 m (60 ft) | - | [구르족 사냥꾼 전사 (손도끼)](../../creatures/gur-hunter-warrior-handaxe.md), [구르족 사냥꾼 전사 (시미터)](../../creatures/gur-hunter-warrior-scimitar.md) 및 [구르족 사냥꾼 명사수](../../creatures/gur-hunter-sharpshooter.md) 소환 |
| [지옥 추적자 유르기르](../../features/actions/hellstalker-yurgir.md) | 행동 | 행동 | 18 m (60 ft) | - | [유르기르](../../creatures/yurgir.md) 소환 |
| [임기응변 근접 무기 (추가 행동)](../../features/actions/improvised-melee-weapon-bonus-action.md) | 행동 | 추가 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 물체 [타격](../../core-rules/damage-types/bludgeoning.md) [넘어짐](../../conditions/prone.md) 적용 |
| [임기응변 근접 무기](../../features/actions/improvised-melee-weapon.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 물체 [타격](../../core-rules/damage-types/bludgeoning.md) [넘어짐](../../conditions/prone.md) 적용 |
| [소각 (소각 발사기)](../../features/actions/incinerate-incineration-caster.md) | 행동 | 행동 턴마다 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 10d6 [화염](../../core-rules/damage-types/fire.md) [과열](../../conditions/overheating.md) 적용 |
| [활력의 불꽃](../level-4/invigorating-flame.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 18 m (60 ft) 30 m (100 ft) (반경) | - | [활력을 얻은 노예](../../conditions/invigorated-thrall.md) 적용 [마그마 메핏](../../creatures/magma-mephit.md) 및 [용암 원소](../../creatures/lava-elemental-creature.md) 소환 |
| [검은 손 불러내기](../../features/actions/invoke-the-black-hand.md) | 행동 | 전투마다 | - | - | [폭정의 아바타](../../conditions/avatar-of-tyranny.md) 적용 |
| [강철손 척탄병](../../features/actions/ironhand-grenadiers.md) | 행동 | 행동 | 18 m (60 ft) | - | [강철손 척탄병](../../creatures/ironhand-grenadier.md) 소환 |
| [도약 (개구리)](../../features/actions/jump-frog.md) | 행동 | 추가 행동 + 이동 속도 | 18 m (60 ft) | - |  |
| [도약 (달리기)](../../features/actions/jump-running.md) | 행동 | 턴마다 | [도약](../../features/actions/jump.md) | - |  |
| [도약](../../features/actions/jump.md) | 행동 | 추가 행동 + 이동 속도 | 4.5 m (15 ft) | - |  |
| [카서스파의 손아귀](../level-6/karsite-grip.md) | 6레벨 주문 | 행동 | 60 m (200 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d8 [역장](../../core-rules/damage-types/force.md) [멍해짐](../../conditions/dazed.md) 및 [약한 악력](../../conditions/weak-grip.md) 적용 |
| [쿠오토아 복사](../../features/actions/kuo-toa-acolytes.md) | 행동 | 행동 | 18 m (60 ft) | - | [마클룸파의 챔피언](../../creatures/champion-of-mahkloompah.md), [마클룸파의 신봉자](../../creatures/devotee-of-mahkloompah.md) 및 [마클룸파의 개종자](../../creatures/proselyte-of-mahkloompah.md) 소환 |
| [공중 부양 (일리시드 능력)](../../features/actions/levitate-illithid-power.md) | 행동 | 이동 속도 | 18 m (60 ft) | - |  |
| [로로아칸의 화염 폭풍](../../features/actions/lorroakans-firestorm.md) | 행동 | 행동 | 30 m (100 ft) 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 10d6 [화염](../../core-rules/damage-types/fire.md)+ 10d6 [역장](../../core-rules/damage-types/force.md) |
| [유인의 노래](../../features/actions/luring-song.md) | 행동 | - | 25 m (83 ft) (반경) | - | [노래](../../conditions/singing.md) 적용 |
| [여족장의 부름](../../features/actions/matriarchs-call.md) | 행동 | 행동 2턴마다 | 3 m (10 ft) | - | [새끼 위상 거미](../../creatures/phase-spiderling.md) 소환 |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22IgnoreVisionBlock%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
