---
id: isharmful-spell-flag
title_en: IsHarmful (spell flag)
title_ko: IsHarmful (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/IsHarmful_(spell_flag)
source_revision: 449174
source_lastmod: '2026-11-26T20:48:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IsHarmful (주문 플래그) (IsHarmful (spell flag))

**IsHarmful**은 특정 상황에서 행동이 해로운 것으로 간주되는지를 나타내는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)다. 이 플래그는 주로 [성역](../../conditions/sanctuary-condition.md), [매혹](../../conditions/charmed.md), [위풍당당: 불리점](../../conditions/panache-disadvantage.md) 상태가 어떤 행동에 의해 해제되어야 하는지 판단하는 데 쓰인다.

이 플래그가 중립 NPC가 행동에 반응하는 방식에 반드시 영향을 주는 것은 아니다. [전염](../level-5/contagion.md)처럼 해로운 것으로 태그되어 있지만 NPC에게 사용해도 반응을 유발하지 *않는* 주문도 있다.

일부 행동이나 게임 내부 효과는 크리처에게 피해를 주는데도 `IsHarmful` 플래그가 없다. 따라서 [매혹](../../conditions/charmed.md) 및 [위풍당당: 불리점](../../conditions/panache-disadvantage.md) 효과를 해제하지 않으며, 대상에게 [성역](../../conditions/sanctuary-condition.md)이 있어도 사용할 수 있다. 알려진 예는 다음과 같다:

일반:

- [산성 숨결](../../features/actions/acid-breath.md) - 드래곤본의 모든 숨결 능력. 단, 별빛 드래곤의 눈부신 숨결은 제외된다.
- [칼날 방벽](../level-6/blade-barrier.md)
- [황폐](../level-4/blight.md)
- [번개 소환](../level-3/call-lightning.md)
- [연쇄 번개](../level-6/chain-lightning.md)
- [에바드의 검은 촉수](../level-4/evards-black-tentacles.md)
- [수호의 문양](../level-3/glyph-of-warding.md)
- [헬크롤러](../../features/actions/hellcrawler.md)
- [하다르의 굶주림](../level-3/hunger-of-hadar.md)
- [얼음 폭풍](../level-4/ice-storm.md)
- [달빛 광선](../level-2/moonbeam.md)
- [사이오닉 역류](../../features/illithid-powers/psionic-backlash.md)
- [새벽의 광휘](../../features/actions/radiance-of-the-dawn.md)
- [가시 채찍](../level-0/thorn-whip.md) (및 [슬픔의 채찍](../level-0/sorrowful-lash.md))
- [화염 벽](../level-4/wall-of-fire.md)
- [얼음 벽](../level-6/wall-of-ice.md)
- [가시 벽](../level-6/wall-of-thorns.md)

피해를 주는 상태:

- [아가시스의 갑옷](../level-1/armour-of-agathys.md)
- [손짓하는 어둠](../level-4/beckoning-darkness.md)
- [타오르는 보복](../../features/actions/blazing-retaliation.md)
- [화염 방패](../level-4/fire-shield.md)
- [금속 가열: 피해 재적용](../level-2/heat-metal-reapply-damage.md)
- [환영 살해자](../level-4/phantasmal-killer.md) - 피해 적용 부분만 해당한다. 주문 자체에는 `IsHarmful`이 있다.

[야생 변신](../../features/actions/wild-shape.md):

- [땅굴 파기 (대지 미르미돈)](../../features/actions/burrow-earth-myrmidon.md)
- [부식성 침](../../features/actions/corrosive-spit.md) (딜로포사우루스)
- [짓누르는 비행 (아울베어 야생 변신)](../../features/actions/crushing-flight-owlbear-wild-shape.md)
- [폭발성 고드름](../../features/actions/explosive-icicle.md) (물 미르미돈)
- [덮치기 (딜로포사우루스)](../../features/actions/pounce-dilophosaurus.md)
- [덮치기 (표범)](../../features/actions/pounce-panther.md)
- [격노의 소용돌이](../../features/actions/raging-vortex.md) (공기 미르미돈)
- [진흙 투척](../../features/actions/sludgy-sling.md) (대지 미르미돈)

[소환수](../../disambiguation/summon.md):

- [땅굴 파기 (대지 미르미돈)](../../features/actions/burrow-earth-myrmidon.md)
- [죽음의 폭발 (냉기)](../../features/actions/death-burst-cold.md) (얼음 메핏)
- [죽음의 폭발 (진흙)](../../features/actions/death-burst-mud.md) (진흙 메핏)
- [분출하는 불씨](../../features/actions/erupting-cinder.md) (화염 정령)
- [폭발성 고드름](../../features/actions/explosive-icicle.md) (물 미르미돈)
- [분출하는 공기](../../features/actions/gushing-air.md) (공기 정령)
- [진흙 던지기](../../features/actions/mud-fling.md) (진흙 메핏)
- [태초의 돌풍](../../features/actions/primordial-gales.md) (공기 정령)
- [격노의 소용돌이](../../features/actions/raging-vortex.md) (공기 미르미돈)
- [지진 타격](../../features/actions/seismic-strike.md) (대지 정령)
- [진흙 투척](../../features/actions/sludgy-sling.md) (대지 미르미돈)
- [쏘기 (임프)](../../features/actions/sting-imp.md)
- [시냅스 방출 (어스)](../../features/actions/synaptic-discharge-us.md)

NPC 능력:

- [생명력 흡수](../../features/actions/life-drain.md)
- [생명력 흡수 (어둠의 심판관)](../level-4/life-drain-dark-justiciar.md)
- [질투 어린 탐욕](../../features/actions/jealous-avarice.md)
- [신비술사 캐리온의 악독한 저주](../level-6/mystic-carrions-vile-curse.md)
- [압도적인 슬픔](../level-4/overwhelming-grief.md)
- [날카로운 돌](../../features/actions/sharp-rock.md)
- [시냅스 방출](../../features/actions/synaptic-discharge.md)
- [돌 던지기](../../features/actions/throw-stone.md)
- [상처의 광선](../level-3/wounding-ray.md)

## IsHarmful이 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [적 배척](../../features/actions/abjure-enemy.md) | 행동 | 행동 + 맹세 변환 충전 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [적 배척: 공포](../../conditions/abjure-enemy-frightened.md) 및 [적 배척: 감속](../../conditions/abjure-enemy-slow.md) 적용 |
| [지능 흡수](../../features/illithid-powers/absorb-intellect.md) | 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 9 m (30 ft) | [지능](../../core-rules/abilities/intelligence.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d8 [치유](../../core-rules/healing.md) (최초 적용 시)+ 2d8 [치유](../../core-rules/healing.md) (1턴 후)+ 3d8 [치유](../../core-rules/healing.md) (2턴 후)+ 4d8 [치유](../../core-rules/healing.md) (3턴 후) [흡수한 지능](../../conditions/absorbed-intellect-stage-1.md) 적용 |
| [산성 분사](../level-0/acid-splash.md) | 소마법 | 행동 | 18 m (60 ft) 2 m (7 ft) (반경) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d6 [산성](../../core-rules/damage-types/acid.md) ([민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) 성공 시 무효) |
| [산성 역류](../../features/actions/acidic-regurgitation.md) | 행동 | 행동 턴마다 | 4 m (13 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 6d8 + [근력 수정치](../../core-rules/abilities/strength.md) [산성](../../core-rules/damage-types/acid.md) [적당히 취함](../../conditions/moderately-inebriated.md) 적용 |
| [마녀의 화살 발동](../level-0/activate-witch-bolt.md) | 소마법 | 행동 | 30 m (100 ft) | - | 1d12 [번개](../../core-rules/damage-types/lightning.md) |
| [접착 채찍](../../features/actions/adhesive-whip.md) | 행동 | 추가 행동 | 15 m (50 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | [넘어짐](../../conditions/prone.md) 적용 |
| [적의의 비명](../../features/actions/animus-screech.md) | 행동 | 행동 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 4d6 [정신](../../core-rules/damage-types/psychic.md) [혼란](../../conditions/confused.md) 적용 |
| [아라벨라의 그림자 얽힘](../level-1/arabellas-shadow-entangle.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [비전 사격: 추방의 화살](../../features/actions/arcane-shot-banishing-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해 [추방](../../conditions/banished.md) 적용 |
| [비전 사격: 현혹의 화살](../../features/actions/arcane-shot-beguiling-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md) [매혹](../../conditions/charmed.md) 적용 |
| [비전 사격: 폭발의 화살](../../features/actions/arcane-shot-bursting-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 5 m (17 ft) (반경) | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 2d6 [역장](../../core-rules/damage-types/force.md) |
| [비전 사격: 약화의 화살](../../features/actions/arcane-shot-enfeebling-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [사령](../../core-rules/damage-types/necrotic.md) [허약](../../conditions/feeble.md) 적용 |
| [비전 사격: 붙잡는 화살](../../features/actions/arcane-shot-grasping-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [독](../../core-rules/damage-types/poison.md)+ 2d6 [참격](../../core-rules/damage-types/slashing.md) (이동 시 턴마다) [붙잡는 화살: 얽힘](../../conditions/grasping-arrow-entangled.md) 적용 |
| [비전 사격: 관통의 화살](../../features/actions/arcane-shot-piercing-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 자신 10 m (33 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md) |
| [비전 사격: 추적의 화살](../../features/actions/arcane-shot-seeking-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [역장](../../core-rules/damage-types/force.md) [요정불](../../conditions/faerie-fire-condition.md) 적용 |
| [비전 사격: 그림자 화살](../../features/actions/arcane-shot-shadow-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md) [실명](../../conditions/blinded.md) 적용 |
| [궁수의 눈](../../features/actions/archers-eye.md) | 무기 행동 | 행동 | 18 m (60 ft) | [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해 |
| [하다르의 팔](../level-1/arms-of-hadar.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 자신 3 m (10 ft) (반경) | [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d6 [사령](../../core-rules/damage-types/necrotic.md) [하다르의 팔](../../conditions/arms-of-hadar-condition.md) 적용 |
| [얼음 화살 (함정)](../../features/actions/arrow-of-ice-trap.md) | 행동 | - | 18 m (60 ft) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d4 [냉기](../../core-rules/damage-types/cold.md) |
| [승천자의 물기](../../features/actions/ascendant-bite.md) | 행동 | 추가 행동 [짧은 휴식](../../core-rules/resting.md) | 1.5 m (5 ft) | - | 6d6 [사령](../../core-rules/damage-types/necrotic.md) (대상에게) 6d6 [치유](../../core-rules/healing.md) (자신에게) [해피](../../conditions/happy.md) 및 [무혈](../../conditions/bloodless.md) 적용 |
| [척추 꺾기](../../features/actions/backbreaker.md) | 무기 행동 | 행동 [짧은 휴식](../../core-rules/resting.md) | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md) [근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d4 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [타격](../../core-rules/damage-types/bludgeoning.md) [넘어짐](../../conditions/prone.md) 적용 |
| [흉조](../../features/actions/bad-omen.md) | 행동 | 행동 턴마다 | 9 m (30 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 [관통](../../core-rules/damage-types/piercing.md) [다이어 레이븐의 저주](../../conditions/curse-of-the-dire-raven.md) 적용 |
| [억압 (주문)](../level-1/bane-spell.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 9 m (30 ft) | [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | [억압](../../conditions/bane-condition.md) 적용 |
| [베인의 분노](../level-4/banes-wrath.md) | 4레벨 주문 | 행동 | 1.5 m (5 ft) | 근접 무기 [명중 굴림](../../core-rules/attacks.md) [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 6d6 [정신](../../core-rules/damage-types/psychic.md) [공포](../../conditions/frightened.md) 적용 |
| [추방의 강타 (근접)](../level-5/banishing-smite-melee.md) | 5레벨 주문 | 행동 + 추가 행동 + 5레벨 주문 슬롯 | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 5d10 [역장](../../core-rules/damage-types/force.md) [추방](../../conditions/banished.md) 적용 |
| [추방의 강타 (원거리)](../level-5/banishing-smite-ranged.md) | 5레벨 주문 | 행동 + 추가 행동 + 5레벨 주문 슬롯 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 5d10 [역장](../../core-rules/damage-types/force.md) [추방](../../conditions/banished.md) 적용 |
| [가시 덩굴](../../features/actions/barbed-vine.md) | 행동 | 행동 | 6 m (20 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md) |
| [부리 공격 (다이어 레이븐)](../../features/actions/beak-attack-dire-raven.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [부리 공격 (그림자 저주에 걸린 큰까마귀)](../../features/actions/beak-attack-shadow-cursed-raven.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d6 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [부리 공격 (큰까마귀 패밀리어)](../../features/actions/beak-attack-raven-familiar.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [저주 부여](../level-3/bestow-curse.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [저주 부여: 추가 피해](../level-3/bestow-curse-additional-damage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d8 [사령](../../core-rules/damage-types/necrotic.md) (시전자의 공격마다) [저주: 추가 피해](../../conditions/cursed-additional-damage.md) 적용 |
| [저주 부여: 공격 불리점](../level-3/bestow-curse-attack-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 공격 불리점](../../conditions/cursed-attack-disadvantage.md) 적용 |
| [저주 부여: 매력 불리점](../level-3/bestow-curse-charisma-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 매력](../../conditions/cursed-charisma.md) 적용 |
| [저주 부여: 건강 불리점](../level-3/bestow-curse-constitution-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 건강](../../conditions/cursed-constitution.md) 적용 |
| [저주 부여: 민첩 불리점](../level-3/bestow-curse-dexterity-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 민첩](../../conditions/cursed-dexterity.md) 적용 |
| [저주 부여: 공포](../level-3/bestow-curse-dread.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 공포](../../conditions/cursed-dread.md) 적용 |
| [저주 부여: 지능 불리점](../level-3/bestow-curse-intelligence-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 지능](../../conditions/cursed-intelligence.md) 적용 |
| [저주 부여: 근력 불리점](../level-3/bestow-curse-strength-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 근력](../../conditions/cursed-strength.md) 적용 |
| [저주 부여: 지혜 불리점](../level-3/bestow-curse-wisdom-disadvantage.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 1.5 m (5 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | [저주: 지혜](../../conditions/cursed-wisdom.md) 적용 |
| [물기 (오소리)](../../features/actions/bite-badger.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (워그)](../../features/actions/bite-worg.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 4d6 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (미믹)](../../features/actions/bite-mimic.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) [무기 도난!](../../conditions/weapon-stolen.md) 적용 |
| [물기 (어머니의 혐오)](../../features/actions/bite-mothers-loathing.md) | 행동 | 행동 턴당 1회 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d4 [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (뷸렛)](../../features/actions/bite-bulette.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 4d12 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) [산성](../../conditions/acid-condition.md) 적용 |
| [물기 (알리오라무스)](../../features/actions/bite-alioramus.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d4 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md) [출혈](../../conditions/bleeding.md) 및 [벌어진 상처](../../conditions/gaping-wounds.md) 적용 |
| [물기 (클로커)](../../features/actions/bite-cloaker.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 3d6 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) [벌어진 상처](../../conditions/gaping-wounds.md) 적용 |
| [물기 (뱀파이어 스폰)](../../features/actions/bite-vampire-spawn.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d6 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md)+ 2d6 [사령](../../core-rules/damage-types/necrotic.md) [피 빨림](../../conditions/blood-sapped.md) 적용 |
| [물기 (유령 개)](../../features/actions/bite-ghost-dogs.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 3d6 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [사령](../../core-rules/damage-types/necrotic.md) |
| [물기 (거미)](../../features/actions/bite-spider.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 1 [관통](../../core-rules/damage-types/piercing.md)+ 1d4 [독](../../core-rules/damage-types/poison.md) (내성 실패 시) |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22IsHarmful%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
