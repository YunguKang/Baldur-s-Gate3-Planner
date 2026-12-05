---
id: uncanny-dodge
title_en: Uncanny Dodge
title_ko: 기이한 회피
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Uncanny_Dodge
source_revision: 447511
source_lastmod: '2026-11-28T13:22:17Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Bugs
- Class features
- Passive features
- Toggleable passive features
- Sources of damage reduction
uids:
- UncannyDodge
properties:
  Details:
  - 'Cost: Reaction'
  - Toggleable
---

# 기이한 회피 (Uncanny Dodge)

**기이한 회피**는 [로그](../../classes/rogue.md)가 5레벨에 얻는 켜고 끌 수 있는 지속 효과다. 기이한 회피로 로그는 라운드당 한 번 받는 피해를 줄일 수 있다.

## 설명

번개처럼 빠른 반사신경으로 자신을 보호합니다. 공격에 맞으면 평소 피해의 절반만 받습니다.

## 속성

- **세부 정보**
  - 비용: [반응](../../core-rules/resources.md)
  - 켜고 끌 수 있음

## 기술 정보

UID

`UncannyDodge`

속성 플래그: IsToggled, ToggledDefaultAddToHotbar, ToggledDefaultOn

활성화 컨텍스트: `OnDamaged`, `OnStatusApplied`, `OnTurn`

스탯 펑터 컨텍스트: `OnDamaged`

## 습득 방법

클래스:

- 클래스 레벨 5: [로그](../../classes/rogue.md)

사용하는 크리처:

- [아라즈 오블로드라](../../creatures/araj-oblodra.md), [암살자의 어리석음](../../creatures/assassins-folly.md), [돌로르](../../creatures/dolor.md), [이어스푼](../../creatures/earspoon.md), [엘리엇](../../creatures/elliot.md), [팔린](../../creatures/farlin.md), [물고기 미끼 아르노](../../creatures/fishbait-arno.md), [프리올](../../creatures/friol.md), [게르게란](../../creatures/gergerann.md), [후이도](../../creatures/huido.md), [강철손 척탄병](../../creatures/ironhand-grenadier.md), [레이디 록조](../../creatures/lady-lockjaw.md), [아홉 손가락 킨](../../creatures/nine-fingers-keene.md), [오린](../../creatures/orin.md), [퀘노라 그리슬리](../../creatures/quenora-grisly.md), [스냅본](../../creatures/snapbone.md), [무뚝뚝한 토르발트](../../creatures/terse-torvalt.md), [젠트 엘프](../../creatures/zhent-elf.md), [젠트 하프엘프](../../creatures/zhent-half-elven.md), [젠트모데우스](../../creatures/zhentmodeus.md)

## 비고

- 기이한 회피는 대체로 사용자에게 쓸 수 있는 [반응](../../core-rules/resources.md)이 있어야 하지만, 반응 탭에서 발동 방식을 설정할 수 있는 제대로 된 [반응](../../core-rules/reactions.md)이 아니라 켜고 끄는 지속 효과 능력으로 작동하며, 실제로는 사용자의 [반응](../../core-rules/resources.md)을 소모하지 않는다 (버그 참고).
  - 토글에는 켜짐, 꺼짐, 사용 불가(회색)의 3가지 상태가 있다. "켜짐" 상태일 때 발동해 효과를 적용한다.
- 설명에는 "공격에 맞으면"이라고 되어 있지만, 기이한 회피는 실제로는 받는 피해라면 *무엇에든* 발동할 수 있다. [화염구](../../spells/level-3/fireball.md) 같은 내성 굴림 주문의 피해, [낙하 피해](https://bg3.wiki/wiki/Fall_damage), 심지어 [생명력 수혈](../illithid-powers/transfuse-health.md)로 자신이 입는 피해도 여기에 포함된다.
- 기이한 회피는 [저항](../../core-rules/resistances.md)과 중첩되는 극소수의 곱연산 피해 감소 중 하나다. [원소 약화](dampen-elements.md), [수호의 오라](../actions/aura-of-warding.md), [수호의 유대](../../spells/level-2/warding-bond.md)처럼 피해를 절반으로 줄이는 다른 특성은 대부분 저항을 부여하는 방식으로 작동한다. 저항은 중첩되지 않으므로 그런 효과의 피해 감소도 서로 중첩되지 않는다. 그러나 기이한 회피는 다르게 구현되어 있어서 이런 저항 출처와 중첩*될 수 있고*, 합쳐서 75%의 피해 감소가 된다.
- 기이한 회피는 라운드당 여러 번 발동할 수 있다 (버그 참고).

## 버그

기이한 회피에는 반응 메커니즘과 관련된 버그가 여럿 있다.[1]

- 발동하면 사용자/방어자가 아니라 공격자의 [반응](../../core-rules/resources.md)을 소모한다.
- 서로 다른 공격자에게 맞으면 같은 턴에 여러 번 발동할 수 있다.
  - "꺼짐" 상태가 되면 사용자의 다음 턴까지 발동할 수 없다. 공격자에게는 [반응](../../core-rules/resources.md)이 없고 방어자에게는 있을 때 "꺼짐" 상태가 된다.
  - "사용 불가(회색)" 상태일 때는 일시적으로 발동할 수 없다. 공격자에게 [반응](../../core-rules/resources.md)이 있는 상태에서 발동한 뒤, 그리고 방어자에게 [반응](../../core-rules/resources.md)이 없을 때 이 상태가 된다.
  - 공격자와 방어자 모두 쓸 수 있는 [반응](../../core-rules/resources.md)이 있으면 "사용 불가(회색)"에서 "켜짐" 상태로 다시 활성화될 수 있다.
  - 특정 상태 적용은 사용자/방어자에게 쓸 수 있는 [반응](../../core-rules/resources.md)이 없더라도 "꺼짐" 상태를 막고 기이한 회피를 "켜짐"으로 되돌리는 데 도움이 될 수 있다.
    - [물결치는 역장 갑옷](../../equipment/armour/rippling-force-mail.md) (물리 피해)
    - [아가시스의 갑옷](../../conditions/armour-of-agathys-condition.md) (근접만)
    - [때를 기다림](../../equipment/armour/bided-time.md) (근접만)
    - [화염 방패](../../spells/level-4/fire-shield.md) (근접만)
    - [고양감의 망토](../../conditions/mantle-of-inspiration-condition.md) (근접만)
    - [비전 보호막](../../conditions/arcane-ward-condition.md)
    - [어둠의 심판관 반판금 갑옷 (매우 희귀)](../../equipment/armour/dark-justiciar-half-plate-very-rare.md)
    - [격노](../../conditions/rage-condition.md)
- 사용자 캐릭터의 턴에 기이한 회피가 "사용 불가(회색)" 상태지만 사용자에게 쓸 수 있는 [반응](../../core-rules/resources.md)이 있으면, 자신에게 상태를 적용해 "켜짐"으로 되돌릴 수 있다. 가장 쉬운 방법은 [비살상 피해](../../conditions/non-lethal-damage.md)를 켜거나 끄는 것이다.

## 간단 미리보기

[반응](../../core-rules/resources.md)을 사용해 받는 공격의 피해를 절반으로 줄일 수 있다.

1. ↑ 패치 8에서의 작동 방식에 대한 자세한 설명은 [이 레딧 게시물](https://www.reddit.com/r/BG3Builds/comments/1r7e3yr/uncanny_dodge_how_it_actually_works_and_why_it/)에서 볼 수 있다
