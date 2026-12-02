---
id: find-familiar
title_en: Find Familiar
title_ko: 패밀리어 찾기
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-1
source_url: https://bg3.wiki/wiki/Find_Familiar
source_revision: 418485
source_lastmod: '2026-11-28T13:21:47Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 1 Spells
- Conjuration spells
- Ritual spells
- Actions
uids:
- Target_FindFamiliar_Ritual
properties:
  Cost: Action + Level 1 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Recharge: Short rest'
  - Ritual
---

# 패밀리어 찾기 (Find Familiar)

> 참고: [소환 패밀리어 목록](https://bg3.wiki/wiki/List_of_summoned_familiars)

**패밀리어 찾기**는 [1레벨 소환술 주문](../spells.md)이다. 주문시전자는 전투와 세계 탐험을 도울 수 있는 요정 패밀리어를 소환할 수 있다.

## 설명

패밀리어를 소환한다. 패밀리어는 당신이 선택한 동물의 모습을 취하는 요정 영혼이다

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [1레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 재충전: [짧은 휴식](../../core-rules/resting.md)
  - [의식](../spells.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_FindFamiliar_Ritual`

주문 플래그

CannotTargetCharacter, CannotTargetItems, [HasHighGroundRangeExtension](https://bg3.wiki/wiki/HasHighGroundRangeExtension_(spell_flag)), [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsLinkedSpellContainer](https://bg3.wiki/wiki/IsLinkedSpellContainer_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 습득 방법

클래스:

- 클래스 레벨 1: [위저드](../../classes/wizard.md), [레인저](../../classes/ranger.md) ([야수 길들이기](../../features/passive/beast-tamer.md)를 통해)
- 클래스 레벨 3: [비술 기사](../../classes/subclasses/eldritch-knight.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md), [워락](../../classes/warlock.md) ([사슬의 계약](../../features/passive/pact-of-the-chain.md)을 통해)

특성으로 부여:

- [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)
- [의식 시전자: 무료 주문](../../features/passive/ritual-caster-free-spells.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [패밀리어 찾기 두루마리](https://bg3.wiki/wiki/Scroll_of_Find_Familiar)는 서드파티 도구 없이는 얻을 수 없다.

## 비고

- 예상과 달리 [의식 주문](../spells.md)으로 분류되어 있지만, 이 주문은 설명에 적힌 대로 캐릭터마다 짧은 휴식당 한 번만 시전할 수 있다는 제한이 있다. 소마법 [마법사의 손](../level-0/mage-hand.md)의 표준(종족 특성이 아닌) 버전에도 같은 제한이 있다.
- [패밀리어 찾기: 건방진 쿼짓](find-familiar-cheeky-quasit.md)과 [의식 시전자](../../feats/feats.md) 재주로 부여되는 패밀리어 찾기는 짧은 휴식당 한 번 제한이 각각 따로 적용된다. 이 주문의 여러 버전을 아는 캐릭터는 짧은 휴식 없이 패밀리어를 여러 번(아는 버전마다 한 번씩) 소환할 수 있지만, 한 번에 활성화할 수 있는 패밀리어는 여전히 하나뿐이다.
- 시전자가 현재 파티에서 빠지면 패밀리어는 자동으로 해제된다.
- 위저드가 시전한 경우, 소환된 패밀리어는 시전자가 주문 준비를 해제해도 유지되며, 대부분의 소환수와 달리 긴 휴식 후에도 유지된다.
- 패밀리어 찾기 주문의 모든 버전과 변형은 상호 배타적이다. 캐릭터는 어떤 패밀리어 찾기 주문으로든 한 번에 패밀리어 하나만 소환해 둘 수 있으며, 여기에는 [셔블](find-familiar-cheeky-quasit.md)과 [스크래치](find-familiar-scratch.md) 같은 특수 소환수, [큰까마귀 장갑](https://bg3.wiki/wiki/Raven_Gloves)의 주문 [큰까마귀 쿼스 소환](../level-3/summon-quothe-the-raven.md), [사슬의 계약](../../features/passive/pact-of-the-chain.md)을 맺은 [워락](../../classes/warlock.md)에게 부여되는 추가 선택지도 포함된다. 다만 [어스](https://bg3.wiki/wiki/Conjure_Us)는 패밀리어 찾기의 변형으로 취급되지 않으므로 여기에 포함되지 *않는다*. 이 주문의 다른 버전을 시전하면 현재 소환된 패밀리어가 해제된다.
- [야수 조련사](../../classes/subclasses/beast-master.md) 레인저의 특성인 [동료 소환](../../features/actions/rangers-companion.md)은 패밀리어 찾기와 별개이며, 동시에 활성화될 수 있다.
- 패밀리어는 영약과 물약을 마실 수 있다. 다른 사람이 소지품에서 영약이나 물약을 꺼내 놓으면 패밀리어가 바닥에 놓인 것을 우클릭해 마시거나, 영약이나 물약이 보관함 안에 들어 있지 않다면 동료의 소지품에서 직접 마실 수 있다.
- 패밀리어가 영약을 마실 수는 있지만, [근력](../../core-rules/abilities/strength.md)을 높여도 도약 거리가 늘어나는 것 말고는 쓸모가 없다. 패밀리어의 공격은 *항상* [민첩](../../core-rules/abilities/dexterity.md)을 사용하기 때문이다.
- 큰까마귀는 표준 패밀리어 중 유일하게 고유한 이름 "쿼스"가 붙어 있다. 이는 에드거 앨런 포의 시 "큰까마귀"에 대한 [오마주](https://bg3.wiki/wiki/Cultural_References)이며, 아마도 테리 프래쳇의 디스크월드 소설에 등장하는 큰까마귀 쿼스(그 자체도 "큰까마귀"의 오마주다)에 대한 오마주이기도 할 것이다.
- 패밀리어는 살펴보기와 공격 외에는 환경과 상호작용할 수 없다. 특히 [마법사의 손](../level-0/mage-hand.md)과 달리 땅굴을 탐색하거나 버튼을 누르는 데 쓸 수 없다(다만 버튼과 레버 중 다수는 패밀리어가 공격하면 작동시킬 수 있다). 패밀리어는 물체를 끌 수 있다. 물체를 환기구 위에 올려놓거나 함정 위에서 치우는 것도 여기에 포함된다.
- 표준 패밀리어 찾기 변형의 주문 영창은 **Ex Textura**로, 라틴어로 *"위브로부터"*라는 뜻이다. [패밀리어 찾기: 부](https://bg3.wiki/wiki/Find_Familiar:_Boo)의 영창은 **Invoco Te**로, 라틴어로 *"나는 너를 부른다"*라는 뜻이다.

## 변형

변형 선택:

- [패밀리어 찾기: 고양이](https://bg3.wiki/wiki/Find_Familiar:_Cat)
- [패밀리어 찾기: 게](https://bg3.wiki/wiki/Find_Familiar:_Crab)
- [패밀리어 찾기: 개구리](https://bg3.wiki/wiki/Find_Familiar:_Frog)
- [패밀리어 찾기: 쥐](https://bg3.wiki/wiki/Find_Familiar:_Rat)
- [패밀리어 찾기: 큰까마귀](https://bg3.wiki/wiki/Find_Familiar:_Raven)
- [패밀리어 찾기: 거미](https://bg3.wiki/wiki/Find_Familiar:_Spider)

[사슬의 계약](../../features/passive/pact-of-the-chain.md) 전용 변형:

- [패밀리어 찾기: 임프](find-familiar-imp.md)
- [패밀리어 찾기: 쿼짓](find-familiar-quasit.md)

특정 크리처 하나만 소환할 수 있는, 이 주문의 특수한 별도 변형:

- [패밀리어 찾기: 부](https://bg3.wiki/wiki/Find_Familiar:_Boo) ([민스크](../../creatures/minsc.md) 전용)
- [패밀리어 찾기: 건방진 쿼짓](find-familiar-cheeky-quasit.md) ([약제사의 지하실](../../locations/apothecarys-cellar.md)에서 획득 가능}
- [패밀리어 찾기: 스크래치](find-familiar-scratch.md) ([스크래치](../../creatures/scratch.md)가 [야영지](../../characters/camp-followers.md)에 있고 [스크래치의 공](../../items/other/scratchs-ball.md)을 가지고 있는 경우)
