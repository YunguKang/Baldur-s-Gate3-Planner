---
id: light
title_en: Light
title_ko: 빛
translation: {status: draft, translator: fable, glossary: 0.4-draft}
section: spells/level-0
source_url: https://bg3.wiki/wiki/Light
source_revision: 422847
source_lastmod: '2026-11-28T13:21:31Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Spells that last until long rest
- Spells
- Cantrips
- Evocation spells
- Actions
- Bugs
- Light Emitting
uids:
- Target_Light
properties:
  Cost: Action
  Details: 'Melee: 1.5 m (5 ft)'
---

# 빛 (Light)

> 무기 속성은 [가벼움 (무기 속성)](../../equipment/weapon-properties/light-weapon-property.md) 문서를 참고한다.

**빛**은 [소마법 (방출술)](../spells.md)이다. 물체가 좁은 범위에 빛을 내게 한다.

## 설명

물체에 빛의 오라를 불어넣는다.

한 번에 한 대상에만 적용된다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**: 근접: 1.5 m (5 ft)

## 기술 정보

UID

`Target_Light`

주문 플래그

[HasVerbalComponent](https://bg3.wiki/wiki/HasVerbalComponent_(spell_flag)), [IsMelee](https://bg3.wiki/wiki/IsMelee_(spell_flag)), [IsSpell](https://bg3.wiki/wiki/IsSpell_(spell_flag))

## 상태: 빛

**[빛](../../conditions/light-condition.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 이 물체는 반경 7.5 m (25 ft)의 빛의 오라를 지닌다.

## 습득 방법

클래스:

- 클래스 레벨 1: [바드](../../classes/bard.md), [클레릭](../../classes/cleric.md), [빛 권역](../../classes/subclasses/light-domain.md) (권역 주문), [소서러](../../classes/sorcerer.md), [위저드](../../classes/wizard.md)
- 클래스 레벨 3: [비전 궁수](../../classes/subclasses/arcane-archer.md), [비전 괴도](../../classes/subclasses/arcane-trickster.md), [비술 기사](../../classes/subclasses/eldritch-knight.md)

종족:

- 캐릭터 레벨 1: [하이 엘프](../../races/elf.md), [하이 하프엘프](../../races/half-elf.md)

(*캐릭터 레벨*은 멀티클래스 캐릭터의 모든 클래스 레벨을 합한 값이다.)

재주로 부여: [마법 입문자: 바드](../../features/passive/magic-initiate-bard.md), [마법 입문자: 클레릭](../../features/passive/magic-initiate-cleric.md), [마법 입문자: 소서러](../../features/passive/magic-initiate-sorcerer.md), [마법 입문자: 위저드](../../features/passive/magic-initiate-wizard.md)

아이템으로 부여:

- [인도하는 빛](../../equipment/rings/guiding-light.md)

그 밖의 습득 방법:

- [위저드](../../classes/wizard.md)가 주문책에 [필사](../../core-rules/transcribing-scrolls.md)할 수 있는 두루마리는 없다.

## 비고

- 아군이 아닌 크리처에게 시전하면 시전자의 [주문 내성 난이도](../../core-rules/dice-rolls.md)와 같은 난이도로 [민첩](../../core-rules/abilities/dexterity.md) 내성 굴림을 굴리며, 크리처가 이 내성 굴림에 실패하면 [빛](../../conditions/light-condition.md) 상태가 적용된다.
- 이 주문은 캐릭터에게 시전할 때만 긴 휴식 전까지라는 온전한 상태 지속 시간을 부여한다. 배경 물체나 땅에 놓인 아이템 같은 물체에 빛을 밝히면 상태 지속 시간이 20턴이 된다.
  - 캐릭터에게 시전하면 그 캐릭터의 *활성 무기*에 효과가 적용된다.
- 갑옷 세트 표시 설정이 "야영지"인 캐릭터는 실제로 공격하는 동안에만 빛을 낸다 (이 모드에서는 활성 무기를 집어넣으면 보이지 않기 때문이다). 그래도 주문은 유지되고 있으며, 설정을 기본값으로 되돌리면 빛이 다시 나타난다.
- 빛의 주문 영창은 두 가지다. **Fiat Lux**는 라틴어로 *"빛이 있으라"*, **Sol Invictus**는 라틴어로 *"정복되지 않는 태양"*이라는 뜻이다.
- 빛은 [어둠](../level-2/darkness.md)을 뚫지 못한다.

## 버그

- 이전에 장착했던 무기에 걸린 빛은, 그 무기를 캐릭터가 장착하고 있지도 않고 캐릭터의 소지품에 들어 있지도 않으면 긴 휴식 중에 상태가 사라지지 않는다.
  - 빛 상태는 시전자마다 하나뿐이며, 원래 시전자가 다른 물체에 빛을 걸면 영향을 받던 무기에서 제거할 수 있다. 다른 시전자가 빛을 덮어쓴 뒤 그 시전자가 다른 물체에 빛을 걸어도 된다.
