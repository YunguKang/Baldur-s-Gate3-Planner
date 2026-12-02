---
id: scorching-ray
title_en: Scorching Ray
title_ko: 작열 광선
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Scorching_Ray
source_revision: 444867
source_lastmod: '2026-11-28T13:23:16Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Evocation spells
- Spells that gain benefits at higher levels
- Spells that can be transcribed
- Actions
- Sources of Fire damage
- Bugs
uids:
- Projectile_ScorchingRay
properties:
  Cost: Action + Level 2 Spell Slot
  'Damage: 6~36': 2d6 Fire + 2d6 Fire + 2d6 Fire
  Details:
  - Ranged Spell Attack Roll
  - 'Range: 18 m (60 ft)'
---

# 작열 광선 (Scorching Ray)

> 이에 해당하는 [사원소의 길](../../classes/subclasses/way-of-the-four-elements.md) [몽크](../../classes/monk.md) 주문은 [지옥불의 포옹](../../features/actions/embrace-of-the-inferno.md) 참조.

**작열 광선**은 [2레벨 방출술 주문](../spells.md)이다. 주문시전자가 사거리 안의 대상 하나 이상에게 화염 광선 3발을 발사할 수 있다. 광선마다 [명중 굴림](../../core-rules/attacks.md)을 따로 하며 [화염](../../core-rules/damage-types/fire.md) 피해를 준다.

## 설명

화염 광선 **3**발을 발사한다. 광선마다 2d6 [화염](../../core-rules/damage-types/fire.md) 피해를 준다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **피해: 6~36**: 2d6 [화염](../../core-rules/damage-types/fire.md)+ 2d6 [화염](../../core-rules/damage-types/fire.md)+ 2d6 [화염](../../core-rules/damage-types/fire.md)
- **세부 정보**
  - 원거리 주문 [명중 굴림](../../core-rules/attacks.md)
  - 사거리: 18 m (60 ft)

## 상위 레벨에서

[상위 시전](../../core-rules/upcasting.md): 이 주문을 더 높은 레벨로 시전하면 2레벨을 넘는 주문 슬롯 레벨마다 광선을 하나씩 더 발사한다.

## 기술 정보

UID

`Projectile_ScorchingRay`

주문 플래그

[HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsHarmful](https://bg3.wiki/wiki/IsHarmful_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag)), [RangeIgnoreVerticalThreshold](https://bg3.wiki/wiki/RangeIgnoreVerticalThreshold_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 3: [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [소서러](../../classes/sorcerer.md), [악마](../../classes/subclasses/the-fiend.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 6: [전승 학파](../../classes/subclasses/college-of-lore.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)
- 클래스 레벨 7: [비술 기사](../../classes/subclasses/eldritch-knight.md)
- 클래스 레벨 8: [비전 괴도](../../classes/subclasses/arcane-trickster.md)
- 클래스 레벨 10: [바드](../../classes/bard.md) ([마법의 비밀](../../features/other/magical-secrets.md)을 통해)

아이템으로 부여:

- [폭파의 머리띠](../../equipment/headwear/circlet-of-blasting.md) (재충전: [긴 휴식](../../core-rules/resting.md))
- [불씨와 지글거림의 장갑](https://bg3.wiki/wiki/Gloves_of_Cinder_and_Sizzle) (재충전: [긴 휴식](../../core-rules/resting.md))
- [지옥불 핸드 크로스보우](../../equipment/weapons/hellfire-hand-crossbow.md) (재충전: [짧은 휴식](../../core-rules/resting.md))
- [작열 광선 두루마리](https://bg3.wiki/wiki/Scroll_of_Scorching_Ray)

그 밖의 습득 방법:

- [2레벨 주문 슬롯](../spells.md)이 있는 [위저드](../../classes/wizard.md)는 [작열 광선 두루마리](https://bg3.wiki/wiki/Scroll_of_Scorching_Ray)를 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있다.

## 비고

- 지속 효과와 상태가 주는 추가 피해는 광선 *하나하나*에 적용된다. [주술](../level-1/hex.md), [원소 친화: 피해](../../features/passive/elemental-affinity-damage.md), [헥스블레이드의 저주](../../conditions/hexblades-curse-condition.md), [냉담한 빛의 반지](../../equipment/rings/callous-glow-ring.md)가 그 예다.
- [죽음 방비](../level-4/death-ward.md) 같은 효과가 걸린 같은 크리처에게 광선 공격을 여러 번 가할 때, 1번째 공격이 죽음 방비가 활성화된 크리처를 [쓰러짐](../../conditions/downed.md) 상태로 만들기에 충분했다면, 2번째 공격은 죽음 방비가 발동하기 전에 적용되는 것으로 보인다. 즉 광선 공격 2번 뒤에 크리처는 죽음 방비를 잃지만 생명력 1HP로 남는다.
  - 처음 공격이 광선 3발이면 크리처는 2번째 광선 공격에 쓰러지고 3번째 광선 공격에 다시 맞아 실제로 죽는다.
  - 죽음 방비가 걸린 파티원의 경우 실제로 죽으려면 광선 공격을 6번 받아야 한다. 방비를 깨는 데 2번, 쓰러지는 데 1번, [죽음 내성 굴림](../../core-rules/death-saving-throw.md) 3번을 실패하는 데 3번이다. 이 효과는 [섬뜩한 파동](../level-0/eldritch-blast.md)과 [마법 화살](../level-1/magic-missile.md)처럼 여러 번 적용되는 공격 전부에 해당하는 것으로 보인다([4.1.1.3669438](../../meta/patch-notes.md) 기준).
- 작열 광선의 영창은 *Ardē*로, "불타라/타올라라!"라는 뜻의 라틴어 명령형이다.

## 버그

- 시전자에게 피해를 주거나 내성 굴림을 강요하는 반응을 가진 적(예: 여러 [전설적 행동](../../unsorted/legendary-actions.md)이나 [네더브레인](../../creatures/the-netherbrain.md)의 [응보의 뇌진동](https://bg3.wiki/wiki/Retributive_Brainquake))에게 상위 시전한 작열 광선을 쓰면, 시전자가 방해받기 전에 처음 몇 발만 실제로 발사된다. 시전자와 대상 사이의 거리에 따라 보통 2발 또는 3발이다.
