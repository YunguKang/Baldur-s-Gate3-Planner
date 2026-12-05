---
id: panache
title_en: Panache
title_ko: 위풍당당
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Panache
source_revision: 439051
source_lastmod: '2026-11-28T13:28:46Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
- Bugs
- Patch 8 content
uids:
- Target_Panache
properties:
  Cost: Action
  Details:
  - 'Range: 18 m (60 ft)'
  - 'Targets: Creature that is not a beast, monstrosity, plant, undead, ooze, construct, or elemental'
  - 'Duration: 10 turns'
---

# 위풍당당 (Panache)

**위풍당당**은 [칼잡이](../../classes/subclasses/swashbuckler.md) 로그가 쓸 수 있는 클래스 행동이다.

## 설명

[설득](../../core-rules/skills/persuasion.md) 판정을 굴려 인간형을 현혹하며, 대상은 [통찰](../../core-rules/skills/insight.md) 판정으로 대항해야 합니다. 실패한 적은 [위풍당당: 불리점](../../conditions/panache-disadvantage.md)을 얻고, 그 밖에 실패한 대상은 [매혹](../../conditions/charmed.md) 상태가 됩니다.

야수, 구조물, 원소, 괴물, 식물, 언데드에게는 통하지 않습니다.

높은 난이도 모드에서는 대상이 시전자가 자신에게 마법을 걸었다고 비난할 수 있습니다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 18 m (60 ft)
  - 대상: [야수](../../creatures/beast.md), [괴물](../../creatures/monstrosity.md), [식물](../../races/plant.md), [언데드](../../races/undead.md), [점액](../../creatures/ooze.md), [구조물](../../creatures/construct.md), [원소](../../races/elemental.md)가 아닌 크리처
  - 지속 시간: 10턴

## 기술 정보

UID

`Target_Panache`

주문 플래그

[HasVerbalComponent](../../spells/technical/hasverbalcomponent-spell-flag.md)

## 상태: 위풍당당: 불리점

**[위풍당당: 불리점](../../conditions/panache-disadvantage.md)**

지속 시간: 10턴

- 위풍당당의 시전자를 제외한 모든 적에 대한 [명중 굴림](../../core-rules/attacks.md)에 [불리점](../../core-rules/advantage.md)을 받는다. 또한 시전자가 아닌 적에게는 [기회 공격](../passive/opportunity-attack.md)을 할 수 없다.

## 상태: 매혹

**[매혹](../../conditions/charmed.md)**

지속 시간: 10턴

- 주문시전자를 공격할 수 없다. 주문시전자는 대화에서 [매력](../../core-rules/abilities/charisma.md) [판정](../../core-rules/abilities.md)에 [이점](../../core-rules/advantage.md)을 받는다.

## 습득 방법

클래스:

- 클래스 레벨 9: [칼잡이](../../classes/subclasses/swashbuckler.md)

## 비고

- 이 행동은 [밀치기](shove.md)와 비슷한 대결 기술 판정을 사용한다. 자세한 내용은 [대항](https://bg3.wiki/wiki/Contests) 문서를 참고. 구체적으로는 캐릭터가 [설득](../../core-rules/skills/persuasion.md) 기술 판정을 굴리며, 난이도는 대상의 *수동* 통찰 수치인 10 + [지혜](../../core-rules/abilities/wisdom.md) 수정치 + [숙련 보너스](../../core-rules/proficiency.md)(숙련된 경우) + 기타 보너스와 같다. [통찰](../../core-rules/skills/insight.md) 판정(또는 지혜 판정 전반)에 [이점](../../core-rules/advantage.md)이 있으면 이 난이도에 +5 고정 보너스가 붙고, [불리점](../../core-rules/advantage.md)이 있으면 난이도가 5 낮아진다.

- 어디에도 명시되어 있지 않지만, [위풍당당: 불리점](../../conditions/panache-disadvantage.md) 상태는 칼잡이가 아닌 다른 크리처가 영향받은 개체를 공격하거나 [해로운](../../spells/technical/isharmful-spell-flag.md) 능력의 대상으로 삼으면 해제된다.
- 행동 설명에는 명시되어 있지 않지만, 높은 난이도 모드에서는 대상이 시전자가 자신에게 마법을 걸었다고 비난할 수 있다.

## 버그

- [전쟁 시전자](../../feats/feats.md)나 [장병기의 대가](../../feats/feats.md) 재주가 있는 적은 이 특성의 영향을 받는 중에도 여전히 기회 공격을 한다.
- 코딩 오류 때문에, [위풍당당: 불리점](../../conditions/panache-disadvantage.md) 상태인 적은 다른 대상에게 위풍당당을 활성화해 둔 또 다른 칼잡이 로그에게 여전히 기회 공격을 할 수 있다.
