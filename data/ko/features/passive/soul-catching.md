---
id: soul-catching
title_en: Soul Catching
title_ko: 영혼 포획
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Soul_Catching
source_revision: 433171
source_lastmod: '2026-11-28T13:22:51Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive item features
- Bugs
- Passive features
uids:
- MAG_PHB_SoulCatching_ExtraEffect_Passive
properties:
  _: 'Recharge: Per turn'
---

# 영혼 포획 (Soul Catching)

**영혼 포획**은 [영혼 포획 장갑](../../equipment/handwear/gloves-of-soul-catching.md) 착용자에게 부여되는 지속 효과 특성이다. 비무장 공격이나 던지기 공격을 적중시킨 뒤, 착용자는 생명력 10을 회복하거나 명중 굴림 또는 내성 굴림 한 번에 +5 보너스를 얻을 수 있다. 턴마다 이 중 하나만 쓸 수 있다.

## 설명

턴당 1회, 비무장 공격이 명중하면 [생명력](../../core-rules/hit-points.md) 10을 회복합니다. 또는 치유를 포기하고 다음 턴이 끝날 때까지 [명중 굴림](../../core-rules/attacks.md)이나 [내성 굴림](../../core-rules/saving-throws.md)에 +5 보너스를 얻을 수 있습니다.*[참고: 버그]*

## 속성

- **세부 정보**

- 재충전: 턴마다

## 기술 정보

UID

`MAG_PHB_SoulCatching_ExtraEffect_Passive`

속성 플래그: OncePerTurn

스탯 펑터 컨텍스트: `OnDamage`

## 상태: 정수 움켜쥐기

**[정수 움켜쥐기](../../conditions/grasp-essence.md)**

지속 시간: 2턴

- 비무장 공격으로 크리처를 명중시키면 [생명력](../../core-rules/hit-points.md) 10을 회복하거나, 다음 턴이 끝나기 전까지 [명중 굴림](../../core-rules/attacks.md) 또는 [내성 굴림](../../core-rules/saving-throws.md)에 [이점](../../core-rules/advantage.md)을 얻는 쪽을 선택할 수 있다.

## 습득 방법

장비로 부여:

- [영혼 포획 장갑](../../equipment/handwear/gloves-of-soul-catching.md)

## 버그

- 영혼 포획에는 오류가 많다:
  - 설명에는 '비무장 명중'이 필요하다고 되어 있지만 [정수 움켜쥐기](../../conditions/grasp-essence.md) 상태에는 "비무장 공격으로 크리처를 명중시키면"이라고 되어 있다. 실제로는 피해를 주는 비무장 공격이면 무엇이든 효과를 발동시키며, 월드 아이템을 대상으로 해도 마찬가지다.
  - 설명에는 착용자가 [생명력](../../core-rules/hit-points.md) 10을 회복한다고 되어 있지만, 실제로는 사용하면 치유를 제공하는 자유 행동을 부여한다.
  - 설명에는 착용자가 다음 턴이 끝날 때까지 명중 굴림*과* 내성 굴림에 이점을 얻을 수 있다고 되어 있지만, 정수 움켜쥐기 상태에는 다음 턴이 끝나기 전까지 명중 굴림 *또는* 내성 굴림에 이점을 얻을 수 있다고 되어 있다.
  - 실제로는 이점을 얻지 않는다. 대신 명중 굴림 한 번 또는 내성 굴림 한 번 중 하나에 +5 보너스를 더할지 선택하게 하는 자유 반응이 부여되며, 이를 쓰면 정수 움켜쥐기 상태가 해제된다.
  - 코딩 오류 때문에, 착용자가 임시 생명력이 없는 상태에서 피해를 받으면 정수 움켜쥐기가 해제된다.
