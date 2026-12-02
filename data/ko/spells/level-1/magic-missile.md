---
id: magic-missile
title_en: Magic Missile
title_ko: 마법 화살
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Magic_Missile
source_revision: 444868
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Force damage
- Bugs
uids:
- Projectile_MagicMissile
properties:
  Cost: Action + Level 1 Spell Slot
  'Damage: 6~15': 1d4 + 1 Force + 1d4 + 1 Force + 1d4 + 1 Force
  Details: 'Range: 18 m (60 ft)'
---

# 마법 화살 (Magic Missile)

**마법 화살**은 [1레벨 방출술 주문](../spells.md)이다. 주문시전자가 [역장](../../core-rules/damage-types/force.md) 피해를 주는 여러 발의 투사체로 적을 맞힌다.

## 설명

마법 다트 3발을 쏘며, 각각 1d4 + 1 [역장](../../core-rules/damage-types/force.md) 피해를 준다. 다트는 항상 대상에게 명중한다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **피해: 6~15**: 1d4 + 1 [역장](../../core-rules/damage-types/force.md)+ 1d4 + 1 [역장](../../core-rules/damage-types/force.md)+ 1d4 + 1 [역장](../../core-rules/damage-types/force.md)
- **세부 정보**: 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 레벨마다 다트가 하나씩 추가되며, 추가된 다트도 1d4 + 1 [역장](../../core-rules/damage-types/force.md) 피해를 준다.

## 기술 정보

UID

`Projectile_MagicMissile`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 1: [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

특성으로 부여:

- [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md)
- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [정신의 불꽃](../../equipment/amulets/psychic-spark.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [네어 미서](../../equipment/weapons/neer-misser.md) (재충전: [짧은 휴식](../../core-rules/resting.md))

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)는 [마법 화살 두루마리](https://bg3.wiki/wiki/Scroll_of_Magic_Missile)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 다트마다 대상을 따로 지정할 수 있지만, 주문을 시전하기 전에 모든 대상을 골라야 한다.
- [방패](shield-spell.md)는 그 효과를 받는 대상을 마법 화살에 면역으로 만든다.
- 10레벨 [방출술 학파](../../classes/subclasses/evocation-school.md) [위저드](../../classes/wizard.md) 특성 [강화된 방출술](../../features/passive/empowered-evocation.md)은 화살마다 위저드의 [지능](../../core-rules/abilities/intelligence.md) 수정치를 더한다.
- [정신의 불꽃](../../equipment/amulets/psychic-spark.md)은 마법 화살을 시전할 때마다 다트를 하나 추가한다(예: 주문 레벨 1에서 총 4발).
- [냉담한 빛의 반지](../../equipment/rings/callous-glow-ring.md)는 대상이 [조명](../../conditions/light-condition.md)을 받고 있으면 화살마다 [광휘](../../core-rules/damage-types/radiant.md) 피해 2를 더한다.
- [섬광의 반지](../../equipment/rings/coruscation-ring.md)는 시전자가 조명을 받고 있으면 화살마다 대상에게 [광휘 구체](../../conditions/radiating-orb.md)를 2라운드씩 부여한다.
- [주문 불꽃 지팡이](../../equipment/weapons/the-spellsparkler.md)는 화살마다 시전자에게 [번개 충전](../../conditions/lightning-charges.md) 2를 더한다.
- [죽음 방비](../level-4/death-ward.md) 같은 효과가 있는 크리처 하나에게 화살을 여러 발 맞히는 경우, 1번째 공격이 죽음 방비가 활성화된 크리처를 [쓰러뜨리기](../../conditions/downed.md)에 충분했다면 2번째 공격은 죽음 방비가 발동하기 전에 적용되는 것으로 보인다. 즉 화살 공격 2회 뒤에 크리처는 죽음 방비를 잃지만 생명력 1로 남는다.
  - 처음 공격의 화살이 3발이면 크리처는 2번째 공격에 쓰러지고, 3번째 공격에 다시 맞아 실제로 죽는다.
  - 죽음 방비가 걸린 파티원의 경우 실제로 죽으려면 화살 공격을 6회 받아야 한다. 방비를 깨는 데 2회, 쓰러지는 데 1회, 그리고 [죽음 내성 굴림](../../core-rules/death-saving-throw.md) 3회를 실패시키는 데 3회가 더 필요하다. 이 효과는 [작열 광선](../level-2/scorching-ray.md)과 [섬뜩한 파동](../level-0/eldritch-blast.md)처럼 여러 번 적용되는 공격 모두에 해당하는 것으로 보인다([4.1.1.3669438](../../meta/patch-notes.md) 기준).
- 마법 화살의 영창은 *Tormentum*으로, 라틴어로 "투석기", "투사체", "고통"을 뜻한다.

## 버그

- 시전자에게 피해를 주거나 내성 굴림을 강요하는 반응을 가진 적(예: 여러 [전설적 행동](../../unsorted/legendary-actions.md)과 [네더브레인의](../../creatures/the-netherbrain.md) [응보의 뇌진동](https://bg3.wiki/wiki/Retributive_Brainquake))에게 상위 시전한 마법 화살을 쓰면, 시전자와 대상 사이의 거리에 따라 시전자가 방해받기 전에 화살이 전부 발사되지 않을 수 있다. 그런 적과 근접한 상태에서는 화살이 2발만 발사될 수도 있지만, 화살의 이동 애니메이션이 느리기 때문에 최대 사거리에서는 8발이나 9발 전부를 발사할 수 있다.
