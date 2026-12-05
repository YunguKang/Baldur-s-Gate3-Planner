---
id: canareadamageevade-spell-flag
title_en: CanAreaDamageEvade (spell flag)
title_ko: CanAreaDamageEvade (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/CanAreaDamageEvade_(spell_flag)
source_revision: 449149
source_lastmod: '2026-11-24T22:47:39Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# CanAreaDamageEvade (주문 플래그) (CanAreaDamageEvade (spell flag))

**CanAreaDamageEvade**는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)다. 해당 주문이나 행동의 피해를 [회피 기동](../../features/passive/evasion.md) 또는 [방패의 대가: 막기](../../features/passive/shield-master-block.md)로 피할 수 있는지를 결정한다. 두 특성의 설명과 달리, 엄밀히는 행동에 민첩 [내성 굴림](../../core-rules/saving-throws.md)이 있는지가 아니라 이 플래그가 있는지가 중요하다. 일반적으로 이 플래그는 민첩 내성 굴림으로 피해를 절반으로 줄일 수 있는 효과 범위 피해를 주는 행동에 설정된다.

다만 이 규칙에는 예외가 많다. 예를 들어 [연막가루 폭탄](../../items/consumables/smokepowder-bomb.md)을 던지는 행동에는 이 플래그가 있어 피할 수 있지만, [연막가루 화살](../../items/consumables/smokepowder-arrow.md)을 쏘는 행동에는 없어서 회피 기동이나 방패의 대가의 영향을 받지 않는다. [원초의 쇄도](../../features/actions/primal-stampede.md)(비무장 명중 굴림 사용)나 [서리 숨결](../../features/actions/frost-breath.md)(건강 내성 굴림 사용)처럼 민첩 내성 굴림이 없는데 이 플래그가 있는 행동도 있다. 이런 행동은 민첩 내성 굴림이 없어도 회피 기동과 방패의 대가[1]의 영향을 받는다.

## CanAreaDamageEvade가 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [산성 숨결](../../features/actions/acid-breath.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [산성](../../core-rules/damage-types/acid.md) |
| [산성 분사](../level-0/acid-splash.md) | 소마법 | 행동 | 18 m (60 ft) 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [산성](../../core-rules/damage-types/acid.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 무효) |
| [번개 소환 발동](../level-3/activate-call-lightning.md) | 3레벨 주문 | 행동 | 18 m (60 ft) 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d10 [번개](../../core-rules/damage-types/lightning.md) |
| [폭탄 (번뜩이는 레토르트)](../../features/actions/bomb-brilliant-retort.md) | 행동 | 추가 행동 | 18 m (60 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d4 + 9 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) [침묵](../../conditions/silenced.md) 적용 |
| [황소 돌진](../../features/actions/bull-rush.md) | 행동 | 행동 + 이동 속도 턴마다 | 9 m (30 ft) (직선) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [불타는 손길](../level-1/burning-hands.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 자신 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 [화염](../../core-rules/damage-types/fire.md) |
| [번개 소환](../level-3/call-lightning.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 18 m (60 ft) 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d10 [번개](../../core-rules/damage-types/lightning.md) [번개 소환](../../conditions/call-lightning-condition.md) 적용 |
| [거대한 맹공](../../features/actions/colossal-onslaught.md) | 무기 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 6 m (20 ft) (직선) | 근접 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ [숙련 보너스](../../core-rules/proficiency.md) [무기](../../equipment/weapons/weapons.md) |
| [탄막 소환](../level-3/conjure-barrage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 자신 9 m (30 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d8 [무기](../../equipment/weapons/weapons.md) |
| [탄막 소환: 근접 무기](../level-3/conjure-barrage-melee-weapon.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 자신 9 m (30 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d8 [무기](../../equipment/weapons/weapons.md) |
| [탄막 소환: 원거리 무기](../level-3/conjure-barrage-ranged-weapon.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 자신 9 m (30 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d8 [무기](../../equipment/weapons/weapons.md) |
| [부식성 가래](../../features/actions/corrosive-phlegm.md) | 행동 | 행동 | 14 m (47 ft) 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 + 3 [산성](../../core-rules/damage-types/acid.md) |
| [눈부신 숨결](../../features/actions/dazzling-breath.md) | 행동 | 추가 행동 턴마다 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 + [주문 시전 수정치](../spells.md) [광휘](../../core-rules/damage-types/radiant.md) |
| [죽음의 폭발 (냉기)](../../features/actions/death-burst-cold.md) | 행동 | 행동 | 자신 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [냉기](../../core-rules/damage-types/cold.md) |
| [죽음의 폭발 (구울)](../../features/actions/death-burst-ghoul.md) | 행동 | - | 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d6 [사령](../../core-rules/damage-types/necrotic.md) |
| [죽음의 폭발 (진흙)](../../features/actions/death-burst-mud.md) | 행동 | 행동 | 자신 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [역장](../../core-rules/damage-types/force.md) (수동으로 발동한 경우)+ 2d6 [역장](../../core-rules/damage-types/force.md) (사망 시 발동한 경우) [진흙투성이](../../conditions/muddy.md) 적용 |
| [죽음의 폭발 (화염)](../../features/actions/death-burst-fire.md) | 행동 | - | 자신 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [소화 수액](../../features/actions/digestive-sap.md) | 행동 | 추가 행동 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | [소화액](../../conditions/digestive-juices.md) 적용 |
| [분출하는 불씨](../../features/actions/erupting-cinder.md) | 행동 | 행동 | 18 m (60 ft) 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [화염](../../core-rules/damage-types/fire.md) |
| [폭발 (함정)](../../features/actions/explosion-trap.md) | 행동 | - | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [폭발 (화염주 통)](../../features/actions/explosion-firewine-barrel.md) | 행동 | - | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) |
| [폭발 (기름 통)](../../features/actions/explosion-oil-barrel.md) | 행동 | - | 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d6 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) |
| [폭발 (연기화약 통)](../../features/actions/explosion-smokepowder-barrel.md) | 행동 | - | 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d4 + 18 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) |
| [폭발 (연막가루 가방)](../../features/actions/explosion-smokepowder-satchel.md) | 행동 | - | 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d4 + 9 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) |
| [악마의 화염 폭발](../../features/actions/fiendish-flameblast.md) | 행동 | 추가 행동 | 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d8 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반)+ 4d8 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) [연소](../../conditions/burning-orthonic.md) 적용 |
| [화염 숨결 (마그마 메핏)](../../features/actions/fire-breath-magma-mephit.md) | 행동 | 행동 턴마다 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [화염 숨결 (드래곤)](../../features/actions/fire-breath-dragons.md) | 행동 | 행동 턴마다 | 30 m (100 ft) 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 14d6 [화염](../../core-rules/damage-types/fire.md) [연소](../../conditions/burning.md) 적용 |
| [화염 숨결 (직선)](../../features/actions/fire-breath-line.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [화염 숨결 (원뿔)](../../features/actions/fire-breath-cone.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [화염구](../level-3/fireball.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 18 m (60 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d6 [화염](../../core-rules/damage-types/fire.md) |
| [화염구 (카사도르)](../level-3/fireball-cazador.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 18 m (60 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 10d6 [화염](../../core-rules/damage-types/fire.md) |
| [화염주 폭발](../../features/actions/firewine-explosion.md) | 행동 | 행동 | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [화염](../../core-rules/damage-types/fire.md) |
| [화염 강타](../level-5/flame-strike.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯 | 18 m (60 ft) 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d6 [화염](../../core-rules/damage-types/fire.md)+ 5d6 [광휘](../../core-rules/damage-types/radiant.md) |
| [아베르누스의 불길 (주문)](../level-6/flames-of-avernus-spell.md) | 6레벨 주문 | 행동 | 자신 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d6 [화염](../../core-rules/damage-types/fire.md) |
| [불사조의 화염](../../features/actions/flames-of-the-phoenix.md) | 행동 | 행동 + 4 기 점수 | 18 m (60 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d6 [화염](../../core-rules/damage-types/fire.md) [무술: 비무장 타격](../../conditions/martial-arts-unarmed-strike.md) 적용 |
| [영원한 채무](../../features/actions/forever-indebted.md) | 행동 | - | 3 m (10 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d8 [화염](../../core-rules/damage-types/fire.md) [복수심에 찬 멧돼지](../../creatures/vengeful-boar-creature.md), [복수심에 찬 임프](../../creatures/vengeful-imp-creature.md), [복수심에 찬 메레곤](../../creatures/vengeful-merregon.md) 소환 |
| [서리 숨결](../../features/actions/frost-breath.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (원뿔) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [냉기](../../core-rules/damage-types/cold.md) |
| [수호의 문양: 산성](../level-3/glyph-of-warding-acid.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 9 m (30 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d8 [산성](../../core-rules/damage-types/acid.md) |
| [수호의 문양: 냉기](../level-3/glyph-of-warding-cold.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 9 m (30 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d8 [냉기](../../core-rules/damage-types/cold.md) |
| [수호의 문양: 화염](../level-3/glyph-of-warding-fire.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 9 m (30 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d8 [화염](../../core-rules/damage-types/fire.md) |
| [수호의 문양: 번개](../level-3/glyph-of-warding-lightning.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 9 m (30 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d8 [번개](../../core-rules/damage-types/lightning.md) |
| [수호의 문양: 천둥](../level-3/glyph-of-warding-thunder.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 9 m (30 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d8 [천둥](../../core-rules/damage-types/thunder.md) |
| [그랜드 슬램](../../features/actions/grand-slam.md) | 무기 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 3 m (10 ft) (원) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ [숙련 보너스](../../core-rules/proficiency.md) [천둥](../../core-rules/damage-types/thunder.md) |
| [기름 방출](../../features/actions/greasy-discharge.md) | 행동 | 행동 턴마다 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | [넘어짐](../../conditions/prone.md) 적용 |
| [분출하는 공기](../../features/actions/gushing-air.md) | 행동 | 행동 | 18 m (60 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 + 1 [천둥](../../core-rules/damage-types/thunder.md)+ 2d6 + 1 [천둥](../../core-rules/damage-types/thunder.md) |
| [지옥의 용광로](../../features/actions/hells-furnace.md) | 행동 | 행동 | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) [지옥의 연소](../../conditions/infernal-burning.md) 적용 |
| [지옥불 배기](../../features/actions/hellfire-exhaust.md) | 행동 | 행동 | 자신 3 m (10 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d8 [화염](../../core-rules/damage-types/fire.md)+ 3d8 [화염](../../core-rules/damage-types/fire.md) (대상이 연소 상태인 경우) [들끓는 지옥불](../../conditions/roiling-hellfire.md) 적용 |
| [지옥불 미사일](../../features/actions/hellfire-missiles.md) | 행동 | 행동 | 100 m (333 ft) 6 m (20 ft) (반경) | - | 4d6 [화염](../../core-rules/damage-types/fire.md) (미사일당) |
| [지옥불 보주](../level-6/hellfire-orb.md) | 6레벨 주문 | 행동 전투마다 | 18 m (60 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 20d6 [화염](../../core-rules/damage-types/fire.md) |
| [지옥화염 가르기](../level-0/hellflame-cleave.md) | 소마법 | 행동 [짧은 휴식](../../core-rules/resting.md) | 3 m (10 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [화염](../../core-rules/damage-types/fire.md) [들끓는 지옥불](../../conditions/roiling-hellfire.md) 적용 |
| [얼음 숨결](../../features/actions/ice-breath.md) | 행동 | 행동 턴마다 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [냉기](../../core-rules/damage-types/cold.md) |
| [얼음 폭풍](../level-4/ice-storm.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 18 m (60 ft) 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 [타격](../../core-rules/damage-types/bludgeoning.md)+ 4d6 [냉기](../../core-rules/damage-types/cold.md) |
| [소각](../level-6/incinerate.md) | 6레벨 주문 | 행동 | 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d8 [화염](../../core-rules/damage-types/fire.md) |
| [소각 발사기: 과열](../../features/actions/incineration-caster-overheat.md) | 행동 | 행동 | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d8 [화염](../../core-rules/damage-types/fire.md) |
| [기 공명: 폭발](../../features/actions/ki-resonation-blast.md) | 행동 | 기 점수 턴마다 | 18 m (60 ft) 5 m (17 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 [역장](../../core-rules/damage-types/force.md) (폭발당) |
| [카니아의 유산: 불타는 손길](../level-1/legacy-of-cania-burning-hands.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 [긴 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [화염](../../core-rules/damage-types/fire.md) |
| [번개 화살](../level-3/lightning-arrow.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 18 m (60 ft) 3 m (10 ft) (반경) | 원거리 주문 [명중 굴림](../../core-rules/attacks.md) [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d8 [번개](../../core-rules/damage-types/lightning.md) (주 대상만)+ 2d8 [번개](../../core-rules/damage-types/lightning.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 절반) |
| [번개 줄기](../level-3/lightning-bolt.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 자신 30 m (100 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d6 [번개](../../core-rules/damage-types/lightning.md) |
| [번개 숨결](../../features/actions/lightning-breath.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [번개](../../core-rules/damage-types/lightning.md) |
| [번개 숨결 (안수르)](../../features/actions/lightning-breath-ansur.md) | 행동 | 행동 턴마다 | 60 m (200 ft) 6 m (20 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 12d6 [번개](../../core-rules/damage-types/lightning.md) [전격](../../conditions/shocked.md) 적용 |
| [변형 염수 폭발](../../features/actions/morphic-brine-explosion.md) | 행동 | - | 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d6 [산성](../../core-rules/damage-types/acid.md) |
| [진흙 숨결](../../features/actions/mud-breath.md) | 행동 | 행동 턴마다 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | [진흙투성이](../../conditions/muddy.md) 적용 |
| [바늘 폭발](../../features/actions/needle-burst.md) | 행동 | - | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d8 [관통](../../core-rules/damage-types/piercing.md)+ 1d4 [사령](../../core-rules/damage-types/necrotic.md) |
| [진주포자 발생](../../features/actions/pearlspore-outbreak.md) | 행동 | - | 6 m (20 ft) (반경) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 16d6 [독](../../core-rules/damage-types/poison.md) |
| [독 숨결](../../features/actions/poison-breath.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 자신 5 m (17 ft) (원뿔) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [독](../../core-rules/damage-types/poison.md) |
| [원초의 쇄도](../../features/actions/primal-stampede.md) | 행동 | 행동 + 이동 속도 | 9 m (30 ft) (직선) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d4 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md) [넘어짐](../../conditions/prone.md) 적용 |
| [맹렬한 지옥불](../level-6/ravaging-inferno.md) | 6레벨 주문 | 행동 턴마다 | 18 m (60 ft) 4 m (13 ft) (반경) | [명중 굴림](../../core-rules/attacks.md)[민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 20d6 [화염](../../core-rules/damage-types/fire.md) (조건부) |
| [칼날 돌풍](../../features/actions/razor-gale.md) | 무기 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 4 m (13 ft) (원뿔) | 근접 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ [숙련 보너스](../../core-rules/proficiency.md) [참격](../../core-rules/damage-types/slashing.md) |
| [정말 따뜻한 포옹](../../features/actions/really-warm-hug.md) | 행동 | - | 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d6 [화염](../../core-rules/damage-types/fire.md) (내성 성공 시 절반) |
| [척력 지뢰 (행동)](../../features/actions/repulsion-mine-action.md) | 행동 | - | 5 m (17 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [롤란의 화염구](../level-4/rolans-fireball.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 18 m (60 ft) 4 m (13 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 7d6 [화염](../../core-rules/damage-types/fire.md) [금속 가열](../../conditions/heat-metal-condition.md) 및 [금속 가열: 불리점](../../conditions/heat-metal-disadvantage.md) 적용 |
| [룬가루 통 폭발](../../features/actions/runepowder-barrel-explosion.md) | 행동 | - | 18 m (60 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 10d8 + 40 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) |
| [룬가루 유리병 폭발](../../features/actions/runepowder-vial-explosion.md) | 행동 | - | 18 m (60 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d4 + 18 [역장](../../core-rules/damage-types/force.md) (내성 성공 시 절반) |
| [핏빛 채찍질](../../features/actions/sanguine-lash.md) | 행동 | 턴마다 | 4 m (13 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 8d8 [참격](../../core-rules/damage-types/slashing.md) [출혈](../../conditions/bleeding.md) 적용 |
| [자폭 (강철 감시자 타이탄)](../../features/actions/self-detonate-steel-watcher-titan.md) | 행동 | - | 자신 10 m (33 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 12d12 + 78 [화염](../../core-rules/damage-types/fire.md) |
| [자폭](../../features/actions/self-detonate.md) | 행동 | - | 자신 5 m (17 ft) (원) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d12 + 26 [화염](../../core-rules/damage-types/fire.md) |
| [진흙 투척](../../features/actions/sludgy-sling.md) | 행동 | 행동 | 자신 3 m (10 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [타격](../../core-rules/damage-types/bludgeoning.md) |
| [새끼 거미 폭발](../../features/actions/spiderling-burst.md) | 행동 | 행동 | 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 [화염](../../core-rules/damage-types/fire.md) |
| [폭풍심장 신성](../../features/actions/stormheart-nova.md) | 행동 | 행동 턴마다 | 자신 40 m (133 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 18d10 [번개](../../core-rules/damage-types/lightning.md) [전격](../../conditions/shocked.md) 및 [넘어짐](../../conditions/prone.md) 적용 |
| [휩쓰는 불씨 일격](../../features/actions/sweeping-cinder-strike.md) | 행동 | 행동 + 2 기 점수 | 5 m (17 ft) (원뿔) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 [화염](../../core-rules/damage-types/fire.md) [무술: 비무장 타격](../../conditions/martial-arts-unarmed-strike.md) 적용 |
| [얼음 벽](../level-6/wall-of-ice.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 18 m (60 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 10d6 [냉기](../../core-rules/damage-types/cold.md)+ 10d6 [냉기](../../core-rules/damage-types/cold.md) (벽이 부서질 때) |

## 위 표의 행동이 아니면서 이 플래그가 있는 추가 효과 목록

- [폭죽](../../disambiguation/fireworks.md): 전부
- [수류탄](../../items/consumables/grenades.md): 산성 유리병, 연금술사의 불, 성수, 핏빛 폭발물, 연막가루 폭탄/번뜩이는 레토르트, 가시 구근/고철 파편 수류탄, 충격 수류탄, 오르손 폭발물, 오르손 수류탄, 기습 기반 곰 인형 등 피해를 주는 수류탄 다수.
  - 특히 독 피해 폭탄, 점액 폭탄, 공허 구근은 제외된다.
- [연소의 기름 (상태)](../../conditions/oil-of-combustion-condition.md)
- [가방과 통](../../items/consumables/grenades.md): 전부
- [횃불버섯](../../world/torchstalk.md)
- [함정](../../core-rules/trap.md): 피해를 주는 함정 대부분. [기괴한 팽창](../../conditions/grotesque-distention.md)처럼 함정으로 코딩된 다양한 능력도 포함한다.

## 비고 및 각주

1. ↑ 방패의 대가: 막기에는 피해에 내성 굴림이 있는지 확인하는 추가 조건이 있어, 원초의 쇄도처럼 `CanAreaDamageEvade`는 있지만 내성 굴림이 없는 행동에는 작동하지 않는다. 민첩이 아닌 내성 굴림에는 여전히 작동한다.
