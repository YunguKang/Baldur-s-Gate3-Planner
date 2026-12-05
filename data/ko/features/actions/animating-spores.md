---
id: animating-spores
title_en: Animating Spores
title_ko: 소생 포자
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/actions
source_url: https://bg3.wiki/wiki/Animating_Spores
source_revision: 441121
source_lastmod: '2026-11-30T03:35:41Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Class actions
- Actions
uids:
- Target_AnimatingSpores
properties:
  Cost: Action
  Details:
  - 'Range: 3 m (10 ft)'
  - 'Targets: Corpse of a monstrosity, humanoid, or beast'
  - 'Recharge: Per turn'
---

# 소생 포자 (Animating Spores)

> 이 문서는 글럿이 사용하는 행동에 관한 것이다. 포자의 회합 드루이드가 배우는 비슷한 행동은 [균류 감염](fungal-infestation.md) 문서를 참고.

**소생 포자**는 [글럿](../../creatures/glut.md)과 [스포](../../creatures/spaw.md)가 사용할 수 있는 특수한 클래스 행동으로, 시체를 되살려 자기 편에서 싸우게 한다. 되살아난 크리처는 자신의 행동을 모두 유지하지만 주문 시전은 사용할 수 없다.

## 설명

시체에 포자를 뿌려 자신의 명령을 따르는 포자 하인으로 되살린다.

한 번에 하나의 대상에게만 효과가 있다.<br>구조물, 식물, 기괴체의 시체에는 효과가 없다.

## 속성

- **비용**: [행동](../../core-rules/resources.md)
- **세부 정보**
  - 사거리: 3 m (10 ft)
  - 대상: [괴물](../../creatures/monstrosity.md), [인간형](../../races/humanoid.md), [야수](../../creatures/beast.md)의 시체
  - 재충전: 턴마다

## 기술 정보

UID

`Target_AnimatingSpores`

주문 플래그

[HasSomaticComponent](../../spells/technical/hassomaticcomponent-spell-flag.md), [IsEnemySpell](../../spells/technical/isenemyspell-spell-flag.md)

## 상태: 포자 하인

**[포자 하인](../../conditions/spore-servant.md)**

지속 시간: [긴 휴식](../../core-rules/resting.md) 전까지

- 마이코니드 군주의 소생 포자가 이 죽은 크리처의 몸을 차지해 군주의 뜻대로 움직이고 있다.
- 되살아난 크리처는 [식물](../../races/plant.md)로 분류된다.
- 모든 [공포](../../conditions/technical/frightened-status-group.md) 상태, 모든 [실명](../../conditions/technical/blinded-status-group.md) 상태, [혼미](../../conditions/befuddled-timmask-spores.md), [매혹](../../conditions/charmed.md), [광기의 왕관](../../conditions/crown-of-madness-condition.md), [친구](../../conditions/friends-condition.md), [끔찍한 웃음](../../conditions/hideous-laughter.md), [인간형 포박](../../conditions/hold-person-condition.md), [정신 지배](../../conditions/mind-mastery-condition.md), [유독 연기](../../conditions/noxious-fumes-bibberbang-condition.md), [마비](../../conditions/paralysed.md), [수면](../../conditions/sleeping.md)에 면역이다.
- 크리처는 [독](../../core-rules/damage-types/poison.md) 피해에 저항을 가진다.
- 크리처는 주문을 시전하거나 야생 변신을 할 수 없다.

## 습득 방법

사용하는 크리처: [글럿](../../creatures/glut.md), [스포](../../creatures/spaw.md)

## 비고

- 대상 크리처는 생명력 65%로 되살아난다.
- 이 행동으로는 한 번에 한 크리처만 되살릴 수 있다. 새 크리처를 되살리면 기존 크리처는 죽는다.
- 한 시체는 이 행동으로 한 번만 되살릴 수 있다.
- [글럿](../../creatures/glut.md)이 임시 동료인 동안, 플레이어 캐릭터는 이 행동으로 일부 강력한 괴물을 되살려 직접 조종할 수 있다. 가장 눈에 띄는 예는 [뷸렛](../../creatures/bulette-creature.md)이며, 그 밖에 [미노타우로스](../../creatures/minotaur.md)와 [후크 호러](../../creatures/hook-horror-creature.md) 등이 있다.
  - 또한 언더다크 밖의 시체를 글럿에게 가져와 되살리게 할 수도 있다. 눈에 띄는 예는 [드로르 라즐린](../../creatures/dror-ragzlin.md)으로, [명예](../../core-rules/difficulty.md) 모드에서는 전설적 행동까지 유지한다. 이렇게 하려면 시체가 들어 올릴 수 있을 만큼 가벼워야 하므로, [아울베어](../../creatures/owlbear.md)나 [위상 거미 여족장](../../creatures/phase-spider-matriarch.md)처럼 더 무거운 괴물에게는 쓸 수 없다.
  - 설명에는 적혀 있지 않지만 [악마](../../races/fiend.md)에게는 사용할 수 없다 ([플린드](../../creatures/flind.md)는 예외이며, 플린드는 [인간형 포박](../../spells/level-2/hold-person.md)처럼 [인간형](https://bg3.wiki/wiki/Humanoids)에게만 통하는 주문에도 영향을 받는다).
