---
id: silence
title_en: Silence
title_ko: 침묵
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-2
source_url: https://bg3.wiki/wiki/Silence
source_revision: 423199
source_lastmod: '2026-11-28T13:23:15Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells
- Level 2 Spells
- Illusion spells
- Ritual spells
- Actions
uids:
- Target_Silence
properties:
  Cost: Action + Level 2 Spell Slot
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Creates Area: Silence'
  - Ritual
  - Concentration
---

# 침묵 (Silence)

> 같은 효과의 [그림자의 길](../../classes/subclasses/way-of-shadow.md) 몽크 행동은 [그림자 기예: 침묵](../../features/actions/shadow-arts-silence.md)을 참조.

**침묵**은 [2레벨 환영술 주문](../spells.md)이다. 주문시전자가 사거리 내의 한 범위에 완전한 정적의 구체를 소환할 수 있게 해 준다. 구체 안의 크리처는 [천둥](../../core-rules/damage-types/thunder.md) 피해에 면역이 되고 음성 주문을 시전할 수 없다.

## 설명

소리가 통하지 않는 구체를 만듭니다. 안에 있는 모두가 [침묵](../../conditions/silenced.md) 상태가 되고 [천둥](../../core-rules/damage-types/thunder.md) 피해에 [면역](../../core-rules/damage.md)이 됩니다.

이 주문을 사용하면 대상이 적대적으로 변할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md) + [2레벨 주문 슬롯](../spells.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 범위 생성: 침묵
  - [의식](../spells.md)
  - [집중](../../core-rules/concentration.md)

## 상위 레벨에서

이 주문을 더 높은 레벨로 시전해도 추가 이점은 없다.

## 기술 정보

UID

`Target_Silence`

주문 플래그

CannotTargetItems, [HasSomaticComponent](https://bg3.wiki/wiki/HasSomaticComponent_(spell_flag)), [HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsConcentration](https://bg3.wiki/wiki/IsConcentration_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 범위: 침묵

**[침묵](https://bg3.wiki/wiki/Silence_(area))**지속 시간: 100턴효과 범위: 6 m (20 ft) 반경 오라 안에 머무는 크리처는 [침묵](../../conditions/silenced.md) 상태가 된다. 유형: [소환됨](../../core-rules/areas.md) 상태: 침묵 **[침묵](../../conditions/silenced.md)** • 크리처는 말을 하거나 음성 구성요소가 있는 주문을 시전할 수 없고, [천둥](../../core-rules/damage-types/thunder.md) 피해에 면역이다.

## 습득 방법

클래스:

- 클래스 레벨 3: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [땅의 회합](../../classes/subclasses/circle-of-the-land.md) (사막)
- 클래스 레벨 5: [레인저](../../classes/ranger.md), [헌신의 맹세](../../classes/subclasses/oath-of-devotion.md) (맹세 주문)

그 밖의 습득 방법:

- 7레벨 이상에서 [섬뜩한 영창](../../features/other/eldritch-invocation.md) [고대 비밀의 서](../../features/passive/book-of-ancient-secrets.md)를 선택한 [워락](../../classes/warlock.md)에게도 부여된다. 이렇게 얻은 주문은 [긴 휴식](../../core-rules/resting.md)마다 한 번 시전할 수 있고 [주문 슬롯](../spells.md)을 소모하지 않는다.
- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다. [침묵 두루마리](https://bg3.wiki/wiki/Scroll_of_Silence)는 게임에서 완전히 삭제되었다.

## 비고

- 침묵은 [주문 반격](../level-3/counterspell.md)에 영향을 주지 않는다.
- 침묵은 영향을 받은 캐릭터/개체와 대화를 시작하지 못하게 한다.
- 중립 NPC가 포함되는 범위에 이 주문을 시전하면 전투가 시작될 수 있다.
- 침묵에는 주문 영창이 두 가지 있다. *Silencio*는 라틴어로 "침묵", *Te Astringo Lingua*는 라틴어로 "네 혀를 묶는다"라는 뜻이다.
