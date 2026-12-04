---
id: status-properties-tickingwithsource
title_en: Status properties/TickingWithSource
title_ko: 상태 속성/TickingWithSource
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions/technical
source_url: https://bg3.wiki/wiki/Status_properties/TickingWithSource
source_revision: 330648
source_lastmod: '2026-11-26T22:45:30Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Status properties
---

# 상태 속성/TickingWithSource (Status properties/TickingWithSource)

> 참고: [상태 속성](../../core-rules/conditions.md).

**TickingWithSource**는 [상태 속성](https://bg3.wiki/wiki/Status_property)이다. 이 속성을 가진 효과는 상태의 근원의 턴에 "틱"한다(즉, 효과를 적용하고 남은 지속 시간이 1턴 줄어든다). 보통은 영향받은 크리처의 턴에 이 일이 일어난다. 예를 들어 [영혼 수호자](https://bg3.wiki/wiki/Spirit_Guardians_(condition))(TickingWithSource 속성이 있음)의 영향을 받는 대상은 시전자의 턴에 피해를 받지만, [연소](../burning.md)(이 속성이 없음)의 영향을 받는 대상은 자신의 턴에 피해를 받는다.

이 속성은 [뼈 냉기에 걸림](https://bg3.wiki/wiki/Bone_Chilled)이나 [서리 광선](https://bg3.wiki/wiki/Ray_of_Frost_(condition))처럼 지속 시간이 1턴인 일부 효과에 특히 중요하다. 이 속성이 없으면 이런 효과는 대상의 턴 시작 시 지속 시간이 줄어, 디버프를 한 턴도 적용하지 못하고 즉시 끝난다.

## TickingWithSource 속성을 가진 상태 목록

| 상태 | 효과 |
|---|---|
| [적 배척: 공포](https://bg3.wiki/wiki/Abjure_Enemy:_Frightened) | • 영향받은 크리처는 이동할 수 없다. 공포 상태인 크리처는 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에도 [불리점](../../core-rules/advantage.md)을 받는다. |
| [절대자의 보호막](https://bg3.wiki/wiki/Aegis_of_the_Absolute_(condition)) | • 네더브레인은 다음 턴 시작까지, 이전 라운드에 받은 모든 유형의 피해에 [면역](../../core-rules/resistances.md)이다. |
| [야수의 활력](https://bg3.wiki/wiki/Animalistic_Vitality) | • 영향받은 개체는 60 HP 미만일 때 매 라운드 2d8 [생명력](../../core-rules/hit-points.md)을 회복한다. 또한 이동 속도가 3.5 m (12 ft) 추가된다. *[[참고: 버그](https://bg3.wiki/wiki/Animalistic_Vitality#Bugs)]* |
| [바알 신도 의식 대상](https://bg3.wiki/wiki/Bhaalist_Ritual_Target) | • 신전에 들어가기 위한 시험의 일부로, 영향받은 개체는 영창하는 광신도인 파슬레이어의 표적이 되었다. 파슬레이어는 불경한 의식이 끝나면 [바알의 권능어: 죽음](../../features/actions/bhaals-power-word-kill-ritual.md)을 시전할 수 있다. 파슬레이어의 영창 사거리 55 m (183 ft) 밖으로 나가면 이 효과에 영향받지 않게 된다. 파슬레이어를 처치하면 의식이 멈추고 대결에서 승리한다. |
| [실명](https://bg3.wiki/wiki/Blinded_(Sunbeam)) | • [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 공격과 주문의 사거리가 3 m (10 ft)로 줄어든다.<br>• 실명 상태인 크리처에 대한 명중 굴림은 [이점](../../core-rules/advantage.md)을 얻는다. |
| [뼈 냉기에 걸림](https://bg3.wiki/wiki/Bone_Chilled) | • [생명력](../../core-rules/hit-points.md)을 회복할 수 없다.<br>• [쓰러짐](../downed.md) 상태인 캐릭터를 도울 수 없다.<br>• 언데드라면 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [부서지기 쉬움](https://bg3.wiki/wiki/Brittle) | • 영향받은 개체는 불타는 중에 급격히 식어 [천둥](../../core-rules/damage-types/thunder.md) 및 [타격](../../core-rules/damage-types/bludgeoning.md) 피해에 [취약](../../core-rules/resistances.md)해졌다.<br>• 자신의 턴 시작 시 2d6 [냉기](../../core-rules/damage-types/cold.md) 피해를 받는다. |
| [폭정의 사슬](https://bg3.wiki/wiki/Chain_of_Tyranny) | • 영향받은 개체는 이동 속도가 절반뿐이다. 사슬이 끊어지면 8d8 [역장](../../core-rules/damage-types/force.md) 피해를 받는다. |
| [조여짐](https://bg3.wiki/wiki/Constricted) | • 영향받은 개체는 이동할 수 없다. 이 개체에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻고, 이 개체의 명중 굴림과 [민첩](../../core-rules/abilities/dexterity.md) [내성 굴림](../../core-rules/saving-throws.md)은 [불리점](../../core-rules/advantage.md)을 받는다.<br>• 개체는 턴마다 2d6+2 [관통](../../core-rules/damage-types/piercing.md) 및 1d4 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받는다.<br>• [돕기](../../features/actions/help.md)로 제거할 수 있다. |
| [다이어 레이븐의 저주](https://bg3.wiki/wiki/Curse_of_the_Dire_Raven) | • 다이어 레이븐의 깃털로 표식이 찍혔다. 영향받은 개체에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻는다. |
| [저주: 추가 피해](https://bg3.wiki/wiki/Cursed:_Additional_Damage) | • 주문시전자의 공격이나 주문에서 추가로 1d8 [사령](../../core-rules/damage-types/necrotic.md) 피해를 받는다. |
| [저주: 공격 불리점](https://bg3.wiki/wiki/Cursed:_Attack_Disadvantage) | • 저주의 근원을 상대로 한 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [저주: 매력](https://bg3.wiki/wiki/Cursed:_Charisma) | • [매력](../../core-rules/abilities/charisma.md)을 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [저주: 건강](https://bg3.wiki/wiki/Cursed:_Constitution) | • [건강](../../core-rules/abilities/constitution.md)을 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [저주: 민첩](https://bg3.wiki/wiki/Cursed:_Dexterity) | • [민첩](../../core-rules/abilities/dexterity.md)을 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [저주: 지능](https://bg3.wiki/wiki/Cursed:_Intelligence) | • [지능](../../core-rules/abilities/intelligence.md)을 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [저주: 근력](https://bg3.wiki/wiki/Cursed:_Strength) | • [근력](../../core-rules/abilities/strength.md)을 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [저주: 지혜](https://bg3.wiki/wiki/Cursed:_Wisdom) | • [지혜](../../core-rules/abilities/wisdom.md)를 사용하는 [능력 판정](../../core-rules/abilities.md)과 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [치명적인 명령](https://bg3.wiki/wiki/Deadly_Orders_(condition)) | • 영향받은 개체는 특정한 적을 공격하라는 명령을 받았다.<br>• 이 적을 대상으로 삼을 가능성이 높아지며, 그 적에 대한 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻는다. |
| [먹힌 지성](../devoured-intellect.md) | • [지능](../../core-rules/abilities/intelligence.md)이 턴마다 1씩 감소했다. |
| [주의 분산](https://bg3.wiki/wiki/Distracted) | 주변에 전혀 주의를 기울이지 않는다. 주의를 분산시킨 자의 아군은 이 크리처에 대한 다음 명중 굴림에 [이점](../../core-rules/advantage.md)을 얻는다. |
| [폭발하는 플럼프](https://bg3.wiki/wiki/Exploding_Flumph) | • 이 영혼은 턴 종료 시 폭발한다. 2 m (7 ft) 이내의 각 크리처는 민첩 [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 1d6 [역장](../../core-rules/damage-types/force.md) 피해를 받는다. |
| [폭발 임박!](https://bg3.wiki/wiki/Explosion_Imminent!) | • 빙결 구체가 폭발하며 [오틸루크의 빙결 구체](https://bg3.wiki/wiki/Otiluke's_Freezing_Sphere_(Launch))를 시전한다. |
| [약점 노출 물기](../exposing-bite-condition.md) | • 크리처의 주의가 분산되었다. 2 m (7 ft) 이내에서 이 크리처에게 가하는 다음 공격은 반드시 치명타가 된다. |
| [공포](../frightened.md) | • 이동할 수 없다. 공포 상태인 개체는 [능력 판정](../../core-rules/abilities.md)과 [명중 굴림](../../core-rules/attacks.md)에도 [불리점](../../core-rules/advantage.md)을 받는다. |
| [붙잡힘](https://bg3.wiki/wiki/Grappled_(Shadow_Creeper)) | • 영향받은 개체는 [행동 불능](incapacitated-status-group.md)이며 붙잡혀 있는 동안 피해를 받지 않는다. [돕기](../../features/actions/help.md)로 풀어 주자! |
| [붙잡힘](../grappled.md) | • 영향받은 개체는 [행동 불능](incapacitated-status-group.md)이며 붙잡혀 있는 동안 피해를 받지 않는다. [돕기](../../features/actions/help.md)로 풀어 주자! |
| [유도 화살](../guiding-bolt-condition.md) | • 이 크리처에 대한 다음 [명중 굴림](../../core-rules/attacks.md)은 [이점](../../core-rules/advantage.md)을 얻는다. |
| [금속 가열](https://bg3.wiki/wiki/Heat_Metal_(condition)) | • 크리처가 지닌 금속 무기나 갑옷을 내성 굴림 없이 달군다(무기가 자동으로 우선된다).<br>• 금속 무기를 든 크리처가 첫 [내성 굴림](../../core-rules/saving-throws.md)에 실패하면 무기를 떨어뜨린다.<br>• 크리처가 달궈진 금속 아이템에 닿아 있으면 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다.<br>• 이후 매 턴, 크리처가 여전히 금속에 닿아 있으면 주문시전자는 [금속 가열 재적용](../../spells/level-2/heat-metal-reapply-damage.md)을 사용해 2d8 [화염](../../core-rules/damage-types/fire.md) 피해를 다시 줄 수 있으며, 크리처는 다시 내성 굴림에 성공하지 못하면 아이템을 떨어뜨린다(금속 무기인 경우). |
| [금속 가열: 불리점](https://bg3.wiki/wiki/Heat_Metal:_Disadvantage) | • 시전자의 다음 턴 시작까지 [명중 굴림](../../core-rules/attacks.md)과 [능력 판정](../../core-rules/abilities.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [무리 파괴자](https://bg3.wiki/wiki/Horde_Breaker_(target,_condition)) | • 크리처는 후속 공격에 노출되어 있다. |
| [최면 응시](https://bg3.wiki/wiki/Hypnotic_Gaze_(condition)) | • 이동하거나 행동, 추가 행동, 반응을 할 수 없다.<br>• 주문시전자는 대화에서 [능력 판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 얻는다.<br>• 피해를 받으면 제거된다.<br>• [최면 응시 유지](https://bg3.wiki/wiki/Maintain_Hypnotic_Gaze)로 지속 시간을 연장할 수 있다 |
| [최면](https://bg3.wiki/wiki/Hypnotised) | • [이동](../../core-rules/resources.md)하거나 [행동](../../core-rules/resources.md), [추가 행동](../../core-rules/resources.md), [반응](../../core-rules/resources.md)을 할 수 없다.<br>• 피해를 받거나, [밀쳐짐](../../features/actions/shove.md)을 당하거나, [도움받음](../../features/actions/help.md) 상태가 되면 제거된다. |
| [유인됨](https://bg3.wiki/wiki/Lured) | • 영향받은 개체는 하피의 유혹하는 선율에 이끌려 자신의 턴을 하피에게 다가가는 데 쓰며, 다른 하피의 기회 공격을 유발할 수 있다.<br>• 영향받은 개체는 자신의 턴 시작 시 [난이도](../../core-rules/dice-rolls.md) 13 [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하지 못하면 계속 유인된 상태로 남는다.<br>• 피해를 받거나 [밀쳐짐](../../features/actions/shove.md)을 당하면 상태가 제거된다. |
| [기동 기교 대상](https://bg3.wiki/wiki/Mobile_Flourish_Target_(condition)) | • 바드의 유려한 공격의 대상이 되었다. 바드는 이 크리처 옆으로 순간이동할 수 있다. |
| [편집증적인 꿈](https://bg3.wiki/wiki/Paranoid_Dreams) | • 이 스펙테이터는 공격에 맞으면 공포 속에서 꿈을 꾼다.<br>• 편집증적인 꿈이 5개 쌓이면 전설적 행동을 소모해 [눈알 악몽](https://bg3.wiki/wiki/Ocular_Nightmare)을 시전한다.<br>• 스펙테이터가 눈 광선 중 하나를 사용하면 편집증적인 꿈을 하나 잃는다. |
| [주요 표적](https://bg3.wiki/wiki/Prime_Target) | • [그림](https://bg3.wiki/wiki/Grym)의 분노를 샀다.<br>• 그림은 가능하면 이 크리처를 공격하려 한다. |
| [서리 광선](https://bg3.wiki/wiki/Ray_of_Frost_(condition)) | • [이동 속도](../../core-rules/resources.md)가 3 m (10 ft) 감소한다. |
| [재생](https://bg3.wiki/wiki/Regeneration_(condition)) | • [우드 워드](../../creatures/wood-woad.md)는 덩굴 지면 효과를 지나가면 [생명력](../../core-rules/hit-points.md) 10을 회복한다. 단, 최근에 [화염](../../core-rules/damage-types/fire.md) 피해를 받았다면 회복하지 않는다. |
| [활력을 되찾는 유혈](https://bg3.wiki/wiki/Revitalising_Gore) | • 영향받은 개체는 적의 피에 흠뻑 젖어 있다. 턴마다 2d6 [생명력](../../core-rules/hit-points.md)을 회복한다.<br>• 10레벨에서는 치유량이 턴마다 4d6 [생명력](../../core-rules/hit-points.md)으로 증가한다. |
| [패혈](https://bg3.wiki/wiki/Septic) | • 영향받은 개체는 [건강](../../core-rules/abilities/constitution.md)이 1 감소하고, 건강 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다 |
| [찢어진 갑옷](https://bg3.wiki/wiki/Shredded_Armour) | • [방어력](../../core-rules/armour-class.md)이 2 감소했다.<br>• 치유로 제거된다. |
| [영혼 마비](https://bg3.wiki/wiki/Soulnumbed) | • [추가 행동](../../core-rules/resources.md)이나 [반응](../../core-rules/resources.md)을 할 수 없다. |
| [영혼 수호자](https://bg3.wiki/wiki/Spirit_Guardians_(condition)) | • 영혼들이 영향받은 개체를 공격해 매 턴 피해를 주고 [이동 속도](../../core-rules/resources.md)를 절반으로 줄인다.<br>• 받는 피해는 3d8 [광휘](../../core-rules/damage-types/radiant.md) 또는 3d8 [사령](../../core-rules/damage-types/necrotic.md)이며 [상위 시전](../../core-rules/upcasting.md) 레벨당 1d8이 더해진다.<br>• [지혜](../../core-rules/abilities/wisdom.md) [내성 굴림](../../core-rules/saving-throws.md)에 성공하면 피해가 절반이 된다. |
| [섬뜩한 관성에 걸림](https://bg3.wiki/wiki/Stricken_with_Eldritch_Inertia) | • 영향받은 개체는 상태의 근원이 시전한 주문에 대한 다음 [내성 굴림](../../core-rules/saving-throws.md)에 [불리점](../../core-rules/advantage.md)을 받는다. |
| [외과의의 선택받은 자](https://bg3.wiki/wiki/Surgeon's_Chosen) | • 외과의가 수술을 마치기 위해 요청한 도구를 들고 있다.<br>• 간호사는 [방어력](../../core-rules/armour-class.md)에 +4 보너스를 얻는다. |
| [정밀 타격](../true-strike-condition.md) | • 주문시전자는 이 크리처에 대한 [명중 굴림](../../core-rules/attacks.md)에 [이점](../../core-rules/advantage.md)을 얻는다. |
| [감당할 수 없는 비밀](https://bg3.wiki/wiki/Untenable_Secret_(condition)) | • 끔찍한 비밀에 시달린다. 영향받은 개체는 아군에게 [감당 못 할 비밀 공유](https://bg3.wiki/wiki/Share_Untenable_Secret)를 시전하지 않으면 심신을 쇠약하게 하는 [정신](../../core-rules/damage-types/psychic.md) 피해를 받는다. |
| [뱀파이어 재생](https://bg3.wiki/wiki/Vampire_Regeneration_(condition)) | • 뱀파이어는 햇빛 아래에 있거나 광휘 피해 또는 성수로 인한 피해를 받지 않았다면 자신의 턴 시작 시 [생명력](../../core-rules/hit-points.md) 20을 회복한다. |
| [마녀의 화살](https://bg3.wiki/wiki/Witch_Bolt_(condition)) | • 주문시전자는 매 턴 [행동](../../core-rules/resources.md)을 사용해 자신과 이 크리처를 잇는 전류를 활성화하여 자동으로 1d12 [번개](../../core-rules/damage-types/lightning.md) 피해를 줄 수 있다. |
