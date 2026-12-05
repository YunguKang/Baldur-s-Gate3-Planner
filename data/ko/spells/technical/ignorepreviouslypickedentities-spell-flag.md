---
id: ignorepreviouslypickedentities-spell-flag
title_en: IgnorePreviouslyPickedEntities (spell flag)
title_ko: IgnorePreviouslyPickedEntities (주문 플래그)
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: spells/technical
source_url: https://bg3.wiki/wiki/IgnorePreviouslyPickedEntities_(spell_flag)
source_revision: 448735
source_lastmod: '2026-11-26T21:47:36Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spell flags
---

# IgnorePreviouslyPickedEntities (주문 플래그) (IgnorePreviouslyPickedEntities (spell flag))

**IgnorePreviouslyPickedEntities**는 [주문 플래그](https://bg3.wiki/wiki/Spell_flag)다. 대상을 여럿 선택할 수 있는 주문과 그 밖의 행동에서, 이 플래그는 그 대상들이 서로 달라야 하는지를 결정한다. 예를 들어 [작열 광선](../level-2/scorching-ray.md)에는 이 플래그가 없어서 모든 광선을 같은 크리처에게 겨냥할 수 있다. 반면 [명령](../level-1/command.md)에는 이 플래그가 있어서, 상위 시전했을 때 한 대상을 두 번 선택할 수 없다.

일반적으로 작열 광선 같은 다중 대상 피해 행동은 이 플래그로 제한되지 않고, 명령 같은 다중 대상 제어 주문은 제한된다. 다만 상위 시전한 [실명](../level-2/blindness.md)이나 [감속](../level-3/slow.md)(4레벨로 시전할 때만 해당) 같은 예외가 있다. 이 주문들은 한 대상을 여러 번 선택할 수 있으며, 그 대상은 해당 효과에 대해 내성 굴림을 여러 번 해야 한다.

이 플래그와 직접 관련된 것은 아니지만, [변형 마법: 이중 주문](../../features/passive/metamagic-twinned-spell.md)으로 시전하는 모든 주문도 마찬가지로 서로 다른 크리처만 대상으로 지정할 수 있다.

## IgnorePreviouslyPickedEntities가 있는 행동 목록

| 이름 | 유형 | 비용/재충전 | 사거리/범위 | 굴림 | 효과 |
|---|---|---|---|---|---|
| [동물 친화](../level-1/animal-friendship.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [매혹](../../conditions/charmed.md) |
| [망자 조종: 비행 구울](../level-5/animate-dead-flying-ghoul.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯 | 3 m (10 ft) | - | 소환: [비행 구울 (크리처)](../../creatures/flying-ghoul-creature.md) |
| [망자 조종: 비행 구울 떼](../level-6/animate-dead-flying-ghoul-flock.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [비행 구울 (크리처)](../../creatures/flying-ghoul-creature.md) |
| [망자 조종: 구울](../level-5/animate-dead-ghoul.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯 | 3 m (10 ft) | - | 소환: [구울 (망자 조종)](../../creatures/ghoul-animate-dead.md) |
| [망자 조종: 구울 무리](../level-6/animate-dead-ghoul-pack.md) | 6레벨 주문 | 행동 + 6레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [구울 (망자 조종)](../../creatures/ghoul-animate-dead.md) |
| [망자 조종: 스켈레톤](../level-3/animate-dead-skeleton.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 3 m (10 ft) | - | 소환: [스켈레톤 (망자 조종)](../../creatures/skeleton-animate-dead.md) |
| [망자 조종: 스켈레톤 분대](../level-4/animate-dead-skeleton-squad.md) | 4레벨 주문 | 행동 + 4레벨 주문 슬롯 | 9 m (30 ft) | - | 소환: [스켈레톤 (망자 조종)](../../creatures/skeleton-animate-dead.md) |
| [망자 조종: 좀비](../level-3/animate-dead-zombie.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 3 m (10 ft) | - | 소환: [좀비 (망자 조종)](../../creatures/zombie-animate-dead.md) |
| [억압 (주문)](../level-1/bane-spell.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 9 m (30 ft) | [매력](../../core-rules/abilities/charisma.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [억압](../../conditions/bane-condition.md) |
| [곰의 인내력](../level-2/bears-endurance.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [곰의 인내력](../../conditions/bears-endurance-condition.md) |
| [축복](../level-1/bless.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 9 m (30 ft) | - | 적용: [축복](../../conditions/bless-condition.md) |
| [황소의 힘](../level-2/bulls-strength.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [황소의 힘](../../conditions/bulls-strength-condition.md) |
| [고양이의 우아함](../level-2/cats-grace.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [고양이의 우아함](../../conditions/cats-grace-condition.md) |
| [인간형 매혹](../level-1/charm-person.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [매혹](../../conditions/charmed.md) |
| [명령](../level-1/command.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) |  |
| [명령: 접근](../level-1/command-approach.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 접근](../../conditions/command-approach-condition.md) |
| [명령: 떨어뜨리기](../level-1/command-drop.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [무기 떨어뜨림!](../../conditions/weapon-dropped.md) |
| [명령: 떨어뜨리기 (언데드)](../level-1/command-drop-undead.md) | 1레벨 주문 | 행동[긴 휴식](../../core-rules/resting.md) | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [무기 떨어뜨림!](../../conditions/weapon-dropped.md) |
| [명령: 도주](../level-1/command-flee.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 도주](../../conditions/command-flee-condition.md) |
| [명령: 도주 (언데드)](../level-1/command-flee-undead.md) | 1레벨 주문 | 행동[긴 휴식](../../core-rules/resting.md) | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 도주](../../conditions/command-flee-condition.md) |
| [명령: 엎드리기 (언데드)](../level-1/command-grovel-undead.md) | 1레벨 주문 | 행동[긴 휴식](../../core-rules/resting.md) | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 엎드리기](../../conditions/command-grovel-condition.md) |
| [명령: 엎드리기](../level-1/command-grovel.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 엎드리기](../../conditions/command-grovel-condition.md) |
| [명령: 정지](../level-1/command-halt.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 정지](../../conditions/command-halt-condition.md) |
| [죽음의 무도](../level-5/danse-macabre.md) | 5레벨 주문 | 행동[긴 휴식](../../core-rules/resting.md) | 9 m (30 ft) | - | 소환: [구울 (죽음의 무도)](../../creatures/ghoul-danse-macabre.md) |
| [독수리의 위엄](../level-2/eagles-splendour.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [독수리의 위엄](../../conditions/eagles-splendour-condition.md) |
| [능력 강화](../level-2/enhance-ability.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - |  |
| [악마의 매혹](../level-1/fiendish-charm.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [매혹](../../conditions/charmed.md) |
| [여우의 교활함](../level-2/foxs-cunning.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [여우의 교활함](../../conditions/foxs-cunning-condition.md) |
| [지옥불 저주](../level-1/hellfire-curse.md) | 1레벨 주문 | 추가 행동 | 9 m (30 ft)6 m (20 ft) (반경) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [지옥불 저주](../../conditions/hellfire-curse-condition.md) |
| [영웅심](../level-1/heroism.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [영웅심](../../conditions/heroism-condition.md) |
| [인간형 포박](../level-2/hold-person.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [인간형 포박](../../conditions/hold-person-condition.md) |
| [흉조의 사냥개](../../features/actions/hound-of-ill-omen.md) | 행동 | 추가 행동 + 마술 점수 3[짧은 휴식](../../core-rules/resting.md) | 18 m (60 ft) | - | 소환: [님버스](../../creatures/nimbus.md) |
| [투명 (주문)](../level-2/invisibility-spell.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [투명](../../conditions/invisible.md) |
| [성큼걸음](../level-1/longstrider.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [성큼걸음](../../conditions/longstrider-condition.md) |
| [고양감의 망토](../../features/actions/mantle-of-inspiration.md) | 행동 | 추가 행동 + 바드의 고양감 | 9 m (30 ft) | - | 적용: [고양감의 망토](../../conditions/mantle-of-inspiration-condition.md) 및 [매혹](../../conditions/charmed.md) |
| [집단 상처 치료](../level-5/mass-cure-wounds.md) | 5레벨 주문 | 행동 + 5레벨 주문 슬롯 | 18 m (60 ft) | - | 3d8 + [주문 시전 수정치](../spells.md) [치유](../../core-rules/healing.md) |
| [정신 징수](../../features/actions/mind-tax.md) | 행동 | 추가 행동[짧은 휴식](../../core-rules/resting.md) | 18 m (60 ft) | - | 1d10 [정신](../../core-rules/damage-types/psychic.md)적용: [임시 생명력](../../conditions/temporary-hit-points-8.md) |
| [미라의 자장가](../../features/actions/mummys-lullaby.md) | 행동 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft)6 m (20 ft) (반경) | - | 적용: [수면](../../conditions/sleeping.md) |
| [올빼미의 지혜](../level-2/owls-wisdom.md) | 2레벨 주문 | 행동 + 2레벨 주문 슬롯 | 1.5 m (5 ft) | - | 적용: [올빼미의 지혜](../../conditions/owls-wisdom-condition.md) |
| [사이오닉 암시: 떨어뜨리기](../level-1/psionic-suggestion-drop.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [무기 떨어뜨림!](../../conditions/weapon-dropped.md) |
| [사이오닉 암시: 도주](../level-1/psionic-suggestion-flee.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 도주](../../conditions/command-flee-condition.md) |
| [사이오닉 암시: 엎드리기](../level-1/psionic-suggestion-grovel.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 엎드리기](../../conditions/command-grovel-condition.md) |
| [사이오닉 암시: 정지](../level-1/psionic-suggestion-halt.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [명령: 엎드리기](../../conditions/command-grovel-condition.md) |
| [사이오닉 암시: 침묵](../level-1/psionic-suggestion-hush.md) | 1레벨 주문 | 행동 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [침묵](../../conditions/silenced.md) |
| [소생](../level-3/revivify.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 9 m (30 ft)9 m (30 ft) (반경) | - |  |
| [수면](../level-1/sleep.md) | 1레벨 주문 | 행동 + 1레벨 주문 슬롯 | 18 m (60 ft) | - | 적용: [수면](../../conditions/sleeping.md) |
| [감속](../level-3/slow.md) | 3레벨 주문 | 행동 + 3레벨 주문 슬롯 | 18 m (60 ft) | [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md) | 적용: [감속](../../conditions/slowed.md) |
| [완전 부활](../level-9/true-resurrection.md) | 9레벨 주문 | 행동 | 9 m (30 ft)9 m (30 ft) (반경) | - |  |
