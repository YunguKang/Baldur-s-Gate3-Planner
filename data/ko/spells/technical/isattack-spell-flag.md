---
id: isattack-spell-flag
title_en: IsAttack (spell flag)
title_ko: IsAttack (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/IsAttack_(spell_flag)
source_revision: 448729
source_lastmod: '2026-11-22T07:27:25Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IsAttack (주문 플래그) (IsAttack (spell flag))

**IsAttack**은 대부분 쓰이지 않는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)이다. [추가 공격](../../features/passive/extra-attack.md) 및 비슷한 특성에서 어떤 행동이 공격으로 분류되는지를 결정하지 *않는다*. 어떤 행동이 공격인지를 판단하는 기준은 명중 굴림 유형(예: 근접 무기, 비무장 등)에 따른다.

[IsSpell](isspell-spell-flag.md)(어떤 행동이 정식 주문인지를 실제로 결정한다)과 비교하면, 이 플래그가 게임플레이에 미치는 영향은 아주 작다.

## IsAttack이 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [절대적인 힘](../../features/actions/absolute-power.md) | 무기 행동 | 행동[짧은 휴식](../../core-rules/resting.md) | 무기 | 근접 무기 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ [근력 수정치](../../core-rules/abilities/strength.md) [무기](../../equipment/weapons/weapons.md)+ 1d6 [역장](../../core-rules/damage-types/force.md) |
| [비전 사격: 추방의 화살](../../features/actions/arcane-shot-banishing-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해적용: [추방](../../conditions/banished.md) |
| [비전 사격: 현혹의 화살](../../features/actions/arcane-shot-beguiling-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md)적용: [매혹](../../conditions/charmed.md) |
| [비전 사격: 폭발의 화살](../../features/actions/arcane-shot-bursting-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기5 m (17 ft) (반경) | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해+ 2d6 [역장](../../core-rules/damage-types/force.md) |
| [비전 사격: 약화의 화살](../../features/actions/arcane-shot-enfeebling-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [사령](../../core-rules/damage-types/necrotic.md)적용: [허약](../../conditions/feeble.md) |
| [비전 사격: 붙잡는 화살](../../features/actions/arcane-shot-grasping-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [독](../../core-rules/damage-types/poison.md)+ 2d6 [참격](../../core-rules/damage-types/slashing.md) (이동 시 턴마다)적용: [붙잡는 화살: 얽힘](../../conditions/grasping-arrow-entangled.md) |
| [비전 사격: 관통의 화살](../../features/actions/arcane-shot-piercing-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 자신10 m (33 ft) (직선) | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [무기](../../equipment/weapons/weapons.md) |
| [비전 사격: 추적의 화살](../../features/actions/arcane-shot-seeking-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 1d6 [역장](../../core-rules/damage-types/force.md)적용: [요정불](../../conditions/faerie-fire-condition.md) |
| [비전 사격: 그림자 화살](../../features/actions/arcane-shot-shadow-arrow.md) | 무기 행동 | 행동 + 비전 화살 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md)[지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 일반 무기 피해+ 2d6 [정신](../../core-rules/damage-types/psychic.md)적용: [실명](../../conditions/blinded.md) |
| [가시 덩굴](../../features/actions/barbed-vine.md) | 행동 | 행동 | 6 m (20 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md) |
| [부리 공격 (다이어 레이븐)](../../features/actions/beak-attack-dire-raven.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [부리 공격 (그림자 저주에 걸린 큰까마귀)](../../features/actions/beak-attack-shadow-cursed-raven.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d6 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [부리 공격 (큰까마귀 패밀리어)](../../features/actions/beak-attack-raven-familiar.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (오소리)](../../features/actions/bite-badger.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (워그)](../../features/actions/bite-worg.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 4d6 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (미믹)](../../features/actions/bite-mimic.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[근력](../../core-rules/abilities/strength.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d8 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md)적용: [무기 도난!](../../conditions/weapon-stolen.md) |
| [물기 (뷸렛)](../../features/actions/bite-bulette.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 4d12 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md)적용: [산성](../../conditions/acid-condition.md) |
| [물기 (알리오라무스)](../../features/actions/bite-alioramus.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 2d4 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md)적용: [출혈](../../conditions/bleeding.md) 및 [벌어진 상처](../../conditions/gaping-wounds.md) |
| [물기 (클로커)](../../features/actions/bite-cloaker.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 3d6 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md)적용: [벌어진 상처](../../conditions/gaping-wounds.md) |
| [물기 (유령 개)](../../features/actions/bite-ghost-dogs.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 3d6 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [사령](../../core-rules/damage-types/necrotic.md) |
| [물기 (거미)](../../features/actions/bite-spider.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 1 [관통](../../core-rules/damage-types/piercing.md)+ 1d4 [독](../../core-rules/damage-types/poison.md) (내성 굴림 실패 시) |
| [물기 (곰)](../../features/actions/bite-bear.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d8 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (놀)](../../features/actions/bite-gnoll.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d4 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (하이에나)](../../features/actions/bite-hyena.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (스콰이어)](../../features/actions/bite-squire.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d8 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md)적용: [뼈 냉기에 걸림](../../conditions/bone-chilled.md) |
| [물기 (쥐 전투원)](../../features/actions/bite-rat-combatant.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (기본)](../../features/actions/bite-base.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (박쥐)](../../features/actions/bite-bat.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (그레미쉬카)](../../features/actions/bite-gremishka.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d4 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md)+ 1d6 [역장](../../core-rules/damage-types/force.md) |
| [물기 (딜로포사우루스)](../../features/actions/bite-dilophosaurus.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 1d10 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md)+ 1d8 [산성](../../core-rules/damage-types/acid.md) |
| [물기 (개)](../../features/actions/bite-dog.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d6 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (다이어 울프)](../../features/actions/bite-dire-wolf.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d6 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (초소형 거미)](../../features/actions/bite-tiny-spider.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 1d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md)+ 1d4 [독](../../core-rules/damage-types/poison.md) (내성 굴림 실패 시) |
| [물기 (검치호)](../../features/actions/bite-sabre-toothed-tiger.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d6 + [근력 수정치](../../core-rules/abilities/strength.md) [관통](../../core-rules/damage-types/piercing.md)적용: [넘어짐](../../conditions/prone.md) |
| [물기 (새끼 위상 거미)](../../features/actions/bite-phase-spiderling.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md)+ 1d4 [독](../../core-rules/damage-types/poison.md) |
| [물기 (쥐)](../../features/actions/bite-rat.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1 [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (스펙테이터)](../../features/actions/bite-spectator.md) | 행동 | 행동 | 2 m (7 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d8 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (검 거미)](../../features/actions/bite-sword-spider.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d8 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (늑대)](../../features/actions/bite-wolf.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [물기 (표범)](../../features/actions/bite-panther.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 3d6 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [관통](../../core-rules/damage-types/piercing.md) |
| [눈부신 매복 (근접)](../../features/actions/blinding-ambush-melee.md) | 무기 행동 | 턴마다 | 3 m (10 ft) | 근접 무기 [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 5d10 [광휘](../../core-rules/damage-types/radiant.md)적용: [실명](../../conditions/blinded.md) |
| [눈 깜짝할 사이의 볼트](../../features/actions/blink-of-an-eye-bolt.md) | 무기 행동 | 추가 행동 | 무기 | 원거리 무기 [명중 굴림](../../core-rules/attacks.md) | 일반 무기 피해 |
| [피의 스켈레톤 후려치기](../../features/actions/blood-skeleton-slam.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d8 + [근력 수정치](../../core-rules/abilities/strength.md) [타격](../../core-rules/damage-types/bludgeoning.md)적용: [출혈](../../conditions/bleeding.md) |
| [두꺼비 독](../../features/actions/bufotoxin.md) | 행동 | 행동 | 1.5 m (5 ft) | [건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 1 [산성](../../core-rules/damage-types/acid.md)적용: [두꺼비 독](../../conditions/bufotoxin-condition.md) |
| [불타는 발톱](../../features/actions/burning-claws.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 1d4 + [민첩 수정치](../../core-rules/abilities/dexterity.md) [참격](../../core-rules/damage-types/slashing.md)+ 1d4 [화염](../../core-rules/damage-types/fire.md) |
| [부식성 발톱](../../features/actions/caustic-claws.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 4d8 [산성](../../core-rules/damage-types/acid.md) |
| [발톱 (해그)](../../features/actions/claws-hag.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 2d8 + [근력 또는 민첩 수정치](../../equipment/weapon-properties/finesse.md) [참격](../../core-rules/damage-types/slashing.md) |
| [발톱 (민록)](../../features/actions/claws-meenlock.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md) | 3d4 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md)적용: [마비](../../conditions/paralysed.md) |
| [발톱 (곰 야생 변신)](../../features/actions/claws-bear-wild-shape.md) | 행동 | 행동 | 1.5 m (5 ft) | 근접 비무장 [명중 굴림](../../core-rules/attacks.md) | 2d4 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md) |
| [발톱 (비행 구울)](../../features/actions/claws-flying-ghoul.md) | 행동 | 행동 | 1.5 m (5 ft) | [명중 굴림](../../core-rules/attacks.md)[건강](../../core-rules/abilities/constitution.md) [내성 굴림](../../core-rules/saving-throws.md) | 3d6 + [근력 수정치](../../core-rules/abilities/strength.md) [참격](../../core-rules/damage-types/slashing.md)적용: [마비](../../conditions/paralysed.md) |

[모두 보기](https://bg3.wiki/w/index.php?title=Special:ViewData&tables=actions&fields=_pageName%3Dlink%2C%0Atype%2C%0Aname%2C%0Acontroller_icon%2C%0Aspell_level%2C+spell_school%2C%0Acost%2C+hit_cost%2C%0Afeature_range%2C%0Aaoe%2C+aoe_m%2C%0Aattack_roll%2C%0Asave%2C%0Arecharge%2C%0Adamage_1%2C+damage_1_type%2C+damage_1_info%2C%0Adamage_2%2C+damage_2_type%2C+damage_2_info%2C%0Adamage_3%2C+damage_3_type%2C+damage_3_info%2C%0Adamage_4%2C+damage_4_type%2C+damage_4_info%2C%0Aconditions%2C%0Acreatures%2C%0Aarea%2C%0ACONCAT%28%22name%2C+type%2C+cost-recharge%2C+range-aoe%2C+roll%2C+effects%22%29%3Dcolumns%2C&where=spell_flags+HOLDS+%22IsAttack%22&order_by=name&format=template&offset=50&limit=100&intro=%3Ctable+class%3D%22wikitable+sortable%22+style%3D%22width%3A100%25%3B%22%3E%0A%0A%3Ctr%3E%0A%0A%3Cth%3EName%3C%2Fth%3E%3Cth%3EType%3C%2Fth%3E%3Cth%3ECost%2FRecharge%3C%2Fth%3E%3Cth%3ERange%2FArea%3C%2Fth%3E%3Cth%3ERoll%3C%2Fth%3E%3Cth%3EEffect%3C%2Fth%3E%0A%3C%2Ftr%3E&outro=%3C%2Ftable%3E&more+results+text=View+all&template=Action+table%2Frow&named+args=yes)
