---
id: status-groups
title_en: Status groups
title_ko: 상태 그룹
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: core-rules
source_url: https://bg3.wiki/wiki/Status_groups
source_revision: 447372
source_lastmod: '2026-11-26T23:09:44Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Gameplay mechanics
---

# 상태 그룹 (Status groups)

**상태 그룹**은 [상태](conditions.md)가 속할 수 있는 그룹이다. 상태 그룹은 상태의 특정 동작을 정의하거나, 단순히 상호작용을 위한 표지로 쓰인다. 예를 들어 [SG_RemoveOnRespec](../conditions/technical/sg-removeonrespec.md)은 [재설정](../creatures/withers.md)을 하면 상태가 제거되게 하고, [SG_Cursed](https://bg3.wiki/wiki/SG_Cursed)는 [저주 해제](../spells/level-3/remove-curse.md) 같은 효과의 대상이 되도록 상태를 표시한다.

다음은 모든 상태 그룹의 목록이다. 링크를 누르면 각 그룹의 본 문서로 이동하며, 거기에 그 그룹에 속한 모든 상태와 그 상태 그룹과 상호작용하는 모든 것이 실려 있다.

| 값 | 표시 이름 | 설명 |
|---|---|---|
| [SG_Approaching](../conditions/technical/sg-approaching.md) | - |  |
| [SG_Blinded](../conditions/technical/blinded-status-group.md) | [실명](../conditions/technical/blinded-status-group.md) | 이 그룹에는 [실명](../conditions/blinded.md)과 비슷하게 시야를 방해하는 상태가 들어 있다. 이런 상태로 실명된 동안에는 [기회 공격](../features/passive/opportunity-attack.md), [지옥의 질책](../spells/level-1/hellish-rebuke.md), [투사체 쳐내기](../features/passive/deflect-missiles.md) 같은 여러 [반응](resources.md)을 쓸 수 없다. 시각에 의존하지 않는 크리처는 대체로 모든 실명 상태에 면역이다. |
| [SG_CanBePickedUp](../conditions/technical/sg-canbepickedup.md) | - |  |
| [SG_Charmed](../conditions/technical/charmed-status-group.md) | [매혹](../conditions/technical/charmed-status-group.md) | 이 그룹의 상태는 영향을 받은 크리처의 행동 방식에 영향을 주는 정신 효과다. 이 중 가장 심한 상태는 영향을 받은 크리처가 다른 크리처에게 완전히 조종당하게 한다. |
| [SG_Charmed_Subtle](../conditions/technical/sg-charmed-subtle.md) | - |  |
| [SG_Condition](../conditions/technical/sg-condition.md) | - |  |
| [SG_Confused](../conditions/technical/sg-confused.md) | - |  |
| [SG_Cursed](../conditions/technical/cursed-status-group.md) | [저주](../conditions/technical/cursed-status-group.md) | 전투 중에 방해하거나 해를 끼치는 마법 상태의 그룹이다. |
| [SG_DetectThoughts](../conditions/technical/sg-detectthoughts.md) | - |  |
| [SG_DifficultTerrain](../conditions/technical/difficult-terrain-status-group.md) | - | 이 상태 그룹의 상태는 개체의 이동 속도에 영향을 준다. |
| [SG_Disease](../conditions/technical/diseased-status-group.md) | [질병](../conditions/technical/diseased-status-group.md) | 질병은 대개 평범한 성질의 것으로, 저절로 낫거나 여러 물약과 치유 능력의 도움으로 치료할 수 있다. |
| [SG_Disguise](../conditions/technical/sg-disguise.md) | - |  |
| [SG_Dominated](../conditions/technical/sg-dominated.md) | - | 이 상태 그룹의 상태는 대체로 영향을 받은 개체의 조종권을 상태를 적용한 쪽에 넘긴다. |
| [SG_Doppelganger](../conditions/technical/sg-doppelganger.md) | - |  |
| [SG_DropForNonMutingDialog](../conditions/technical/sg-dropfornonmutingdialog.md) | - | 이 상태 그룹의 상태는 해당 캐릭터가 대화에 들어가면 일시적으로 비활성화된다. |
| [SG_Drunk](../conditions/technical/sg-drunk.md) | - |  |
| [SG_Exhausted](../conditions/technical/sg-exhausted.md) | - |  |
| [SG_Fleeing](../conditions/technical/fleeing-status-group.md) | - | 이 상태 그룹의 상태는 영향을 받은 개체가 상태를 적용한 쪽에게서 도망치게 한다. |
| [SG_Frightened](../conditions/technical/frightened-status-group.md) | [공포](../conditions/technical/frightened-status-group.md) | [공포](../conditions/frightened.md)가 이 유형을 대표하는 상태다. 공포를 부여하는 상태는 대체로 다음 효과를 가진다: • 이동할 수 없다.<br>• [능력 판정](abilities.md)과 [명중 굴림](attacks.md)에 [불리점](advantage.md)을 받는다. |
| [SG_Helpable_Condition](../conditions/technical/sg-helpable-condition.md) | - | 이 상태 그룹의 상태는 [돕기](../features/actions/help.md) 행동으로 제거할 수 있다. |
| [SG_HexbladeCurse](../conditions/technical/sg-hexbladecurse.md) | - |  |
| [SG_Ignore_AOO](../conditions/technical/sg-ignore-aoo.md) | - |  |
| [SG_Incapacitated](../conditions/technical/incapacitated-status-group.md) | [행동 불능](../conditions/technical/incapacitated-status-group.md) | 이 상태 그룹에는 캐릭터가 평소 쓸 수 있는 행동을 바꾸거나 막을 수 있는 모든 [상태](conditions.md)가 들어 있다. |
| [SG_Invisible](../conditions/technical/invisible-status-group.md) | - |  |
| [SG_Light](../conditions/technical/sg-light.md) | - |  |
| [SG_Mad](../conditions/technical/sg-mad.md) | - |  |
| [SG_None](../conditions/technical/sg-none.md) | - |  |
| [SG_Paralyzed](../conditions/technical/paralyzed-status-group.md) | - |  |
| [SG_Petrified](../conditions/technical/petrified-status-group.md) | [석화](../conditions/technical/petrified-status-group.md) | 이 그룹의 상태는 영향을 받은 크리처를 석화시켜 행동 불능으로 만든다. |
| [SG_Poisoned](../conditions/technical/poisoned-status-group.md) | [중독](../conditions/technical/poisoned-status-group.md) | [중독](../conditions/poisoned.md)이 이 유형을 대표하는 상태다. |
| [SG_Poisoned_Story_Nonremovable](../conditions/technical/sg-poisoned-story-nonremovable.md) | - |  |
| [SG_Poisoned_Story_Removable](../conditions/technical/sg-poisoned-story-removable.md) | - |  |
| [SG_Polymorph](../conditions/technical/polymorphed-status-group.md) | [변이](../conditions/technical/polymorphed-status-group.md) | [변이](../conditions/polymorphed.md)가 이 유형을 대표하는 상태다. 이 상태 그룹에는 보통 영향을 받은 개체의 몸이나 형상을 바꾸는 상태가 들어 있다. |
| [SG_Polymorph_BeastShape](../conditions/technical/polymorph-beast-shape-status-group.md) | - |  |
| [SG_Polymorph_BeastShape_NPC](../conditions/technical/sg-polymorph-beastshape-npc.md) | - |  |
| [SG_Possessed](../conditions/technical/possessed-status-group.md) | - |  |
| [SG_Prone](../conditions/technical/prone-status-group.md) | [넘어짐](../conditions/technical/prone-status-group.md) | 넘어뜨리는 상태(보통 [넘어짐](../conditions/prone.md))는 다음 효과를 가진다: • 이동할 수 없고 [행동](resources.md), [추가 행동](resources.md), [반응](resources.md)을 취할 수 없으며, [근력](abilities/strength.md) 및 [민첩](abilities/dexterity.md) [내성 굴림](saving-throws.md)에 [불리점](advantage.md)을 받는다.<br>• 넘어짐 상태의 크리처에 대한 공격은 그 크리처로부터 3 m (10 ft) 이내에서 하면 [이점](advantage.md)을 받는다.<br>• 넘어짐 상태의 크리처가 일어나려면 [이동 속도](resources.md)의 절반을 써야 한다.<br>• 주문에 [집중 중](https://bg3.wiki/wiki/Concentrating)이라면 **넘어짐** 상태가 될 때 집중이 자동으로 깨진다. |
| [SG_Rage](../conditions/technical/sg-rage.md) | - |  |
| [SG_RemoveOnRespec](../conditions/technical/sg-removeonrespec.md) | - | 이 상태 그룹의 상태는 해당 캐릭터를 [재설정](../creatures/withers.md)하면 제거된다. |
| [SG_Restrained](../conditions/technical/restrained-status-group.md) | - | 이 그룹은 크리처의 이동을 물리적으로 방해하는 상태를 아우른다. |
| [SG_ScriptedPeaceBehaviour](../conditions/technical/sg-scriptedpeacebehaviour.md) | - |  |
| [SG_Sleeping](../conditions/technical/sg-sleeping.md) | - |  |
| [SG_Stunned](../conditions/technical/stunned-status-group.md) | [기절](../conditions/technical/stunned-status-group.md) | 이 그룹의 상태는 대체로 영향을 받은 크리처가 어떤 유형의 행동도 취하지 못하게 한다. |
| [SG_Surface](../conditions/technical/sg-surface.md) | - |  |
| [SG_Taunted](../conditions/technical/sg-taunted.md) | - |  |
| [SG_Unconscious](../conditions/technical/unconscious-status-group.md) | [의식 불명](../conditions/technical/unconscious-status-group.md) |  |
| [SG_WeaponCoating](../conditions/technical/sg-weaponcoating.md) | - |  |
