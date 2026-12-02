---
id: calm-emotions
title_en: Calm Emotions
title_ko: 감정 진정
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Calm_Emotions
source_revision: 447330
source_lastmod: '2026-11-30T03:35:41Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Enchantment spells
- Actions
- Bugs
uids:
- Target_CalmEmotions
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'AoE: 6 m (20 ft) Radius'
  - Concentration
---

# 감정 진정 (Calm Emotions)

**감정 진정**은 [2레벨 환혹술 주문](../spells.md)이다. 주문시전자가 대상 크리처의 격한 감정을 마법으로 가라앉힐 수 있게 해 준다. 영향을 받은 대상은 [적대적](https://bg3.wiki/wiki/Hostile)이던 크리처에게 중립이 된다. 또한 주문이 지속되는 동안 매혹이나 공포 상태가 될 수 없다.

## 설명

[인간형](https://bg3.wiki/wiki/Humanoids)은 [매혹](../../conditions/charmed.md)이나 [공포](../../conditions/frightened.md) 상태가 되거나 격분할 수 없습니다.*[참고: 버그]*

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 효과 범위: 반경 6 m (20 ft)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_CalmEmotions`

주문 플래그

[HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 진정됨

**[진정됨](https://bg3.wiki/wiki/Calmed)**

지속 시간: 10턴

- [매혹](../../conditions/technical/charmed-status-group.md)이나 [공포](../../conditions/technical/frightened-status-group.md) 상태가 될 수 없고, [격노](../../features/actions/rage.md)할 수 없다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [대요정](../../classes/subclasses/the-archfey.md)

## 비고

- 이미 매혹, 공포, 격분 상태인 대상에게 사용하면, 이 주문은 정신에 영향을 주는 그 상태들을 즉시 끝낸다.
- 여러 적이 격노와 비슷한 고유 효과를 갖고 있으며, 이는 감정 진정으로 제거할 수 있다. 다음과 같이 [격노 상태 그룹](https://bg3.wiki/wiki/SG_Rage)에 속한 모든 효과가 여기에 해당한다:
  - [아울베어](../../creatures/owlbear.md)가 사용하는 [아울베어의 격노](https://bg3.wiki/wiki/Owlbear's_Rage). 감정 진정은 어미 아울베어의 약화 효과 [괴로움](https://bg3.wiki/wiki/Distressed)도 제거한다.
  - [위상 거미 여족장](../../creatures/phase-spider-matriarch.md)이 사용하는 [거미 여왕의 분노](https://bg3.wiki/wiki/Spider_Queen's_Wrath_(condition))
  - [플린드](../../creatures/flind.md)가 사용하는 [광분의 분노](https://bg3.wiki/wiki/Frenzied_Fury_(condition))
  - [레드캡](https://bg3.wiki/wiki/Redcap_(creature))이 사용하는 [피의 갈망](https://bg3.wiki/wiki/Bloodlust_(condition))
  - [플레시](https://bg3.wiki/wiki/Flesh)의 [광폭화](../../conditions/berserk-condition.md)
  - [사레복 안체프](../../creatures/sarevok-anchev.md)의 [죽음을 부르는 자의 유산](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Sarevok))
  - [오린](../../creatures/orin.md)의 [죽음을 부르는 자의 유산](https://bg3.wiki/wiki/Deathbringer's_Legacy_(condition,_Orin))
  - 오린의 [가장 붉은 안개](https://bg3.wiki/wiki/A_Mist_Most_Scarlet)

## 버그

- 설명과 달리 인간형만 대상으로 지정할 수 있다는 제한은 없다.
