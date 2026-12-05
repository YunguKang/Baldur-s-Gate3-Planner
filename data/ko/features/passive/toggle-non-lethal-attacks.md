---
id: toggle-non-lethal-attacks
title_en: Toggle Non-Lethal Attacks
title_ko: 비살상 공격 전환
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: features/passive
source_url: https://bg3.wiki/wiki/Toggle_Non-Lethal_Attacks
source_revision: 446937
source_lastmod: '2026-11-29T23:33:50Z'
retrieved: '2026-12-02'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Passive features
- Toggleable passive features
uids:
- NonLethal
properties:
  _: Toggleable
---

# 비살상 공격 전환 (Toggle Non-Lethal Attacks)

**비살상 공격 전환**은 대상을 죽이는 대신 기절시킬 수 있게 해 주는, 켜고 끌 수 있는 공통 지속 효과 특성이다. 켜거나 끄면 플레이 가능한 캐릭터로 이루어진 파티 전체에 적용되지만, 패밀리어 같은 소환수에게는 적용되지 않는다.

이 지속 효과가 켜져 있는 동안 [비무장 타격](../actions/unarmed-strike.md)이나 근접 무기 공격으로 크리처의 [생명력](../../core-rules/hit-points.md)이 0이나 1이 되면, 그 크리처는 [의식 불명](../../conditions/knocked-out.md) 또는 [의식 불명 (임시)](../../conditions/knocked-out-temporary.md) 상태가 된다.

## 설명

상대를 죽이는 대신 [의식 불명](../../conditions/knocked-out.md)으로 만든다.

비무장이거나 근접 무기를 사용해야 한다. [언데드](../../races/undead.md), [구조물](https://bg3.wiki/wiki/Constructs), [점액](https://bg3.wiki/wiki/Oozes)에게는 통하지 않는다.

## 속성

- **세부 정보**

- 켜고 끌 수 있음

## 기술 정보

UID

`NonLethal`

속성 플래그: IsToggled, ToggleForParty, ToggledDefaultAddToHotbar

## 상태: 비살상 피해

**[비살상 피해](../../conditions/non-lethal-damage.md)**

- 비살상 피해는 크리처의 생명력을 0으로 만들어도 죽이지 않고, 대신 의식 불명 상태로 남긴다.

## 습득 방법

사용하는 크리처:

- [암폴](../../creatures/amphol.md), [점술사 하크스켈란](../../creatures/augur-harxkellan.md), [드라이벨딕스](../../creatures/drybeldiyx.md), [타락한 바알스폰](../../creatures/fallen-bhaalspawn.md), [가헤이드 슬릭조](../../creatures/gaheid-slickjaw.md), [클라르복스](../../creatures/klarrvox.md), [프릿 옐로브레스](../../creatures/pritt-yellowbreath.md), [파이토니쿠스](../../creatures/pythonicus.md), [수릭사나](../../creatures/surixana.md), [토머스 C. 쿼킬리어스](../../creatures/thomas-c-quirkilious.md), [즈고렐릭](../../creatures/zgorrellik.md)

## 비고

- 전투 중인 크리처에게 [일시적 적대](../../conditions/temporarily-hostile.md) 상태가 있으면 그 크리처는 [의식 불명 (임시)](../../conditions/knocked-out-temporary.md)가 되며, 긴 휴식 후 의식을 되찾는다. 이 상태가 없는 크리처는 긴 휴식 후 영구히 사라지며, 경우에 따라 게임에서 사망한 것으로 처리될 수 있다. 기절한 캐릭터를 치유해도 의식이 돌아오지 않으며, 긴 휴식만이 의식을 되돌린다.
- [의식 불명](../../conditions/knocked-out.md)인 대상에게서도 올챙이, 머리 등을 제외한 대부분의 물건을 여전히 챙길 수 있다.
- 이 특성은 단축바의 "지속 효과" 구역에서 찾을 수 있다(컨트롤러를 쓴다면 행동 원형 메뉴를 펼치면 된다). *"비살상 공격 전환"*이라고 표시되는 아이콘을 눌러야 한다.
- 흥미롭게도 몽크의 [투사체 쳐내기: 되받아치기](../actions/deflect-missiles-redirect.md) 같은 일부 비근접 공격도 이 지속 효과의 덕을 보아, 대상을 죽이는 대신 기절시킬 수 있다.
- 근접 공격으로 생기는 피해는 대부분의 형태가 크리처를 죽이는 대신 기절시킨다([강타](../actions/divine-smite.md), [불협화음](../../equipment/weapons/cacophony.md)의 천둥 피해 등). 하지만 주문 피해는 모두 크리처를 죽인다.
- 근접 무기나 비무장 공격 피해에 직접 더해지는 피해 증가는 개체를 의식 불명으로 만들지만, 피해 계산에 더해지는 증가는 비살상으로 취급되지 않아 피해를 받은 개체를 그대로 죽인다.
- 대부분의 상황에서 게임은 [의식 불명](../../conditions/knocked-out.md)인 캐릭터를 [사망](../../conditions/dead.md)한 것처럼 취급한다. 하지만 게임이 캐릭터를 기절시킨 것을 정당한 결과로 취급하는 경우가 몇 가지 있다.
  - 보통 [어둠의 충동](../../creatures/the-dark-urge-origin.md)으로 플레이하면, [알피라](../../creatures/alfira.md)는 야영지에 도착한 뒤 긴 휴식 때 자신도 모르는 사이에 살해당하게 되어 있다. 그 전에 알피라가 죽거나 기절하면 [퀼 그루츠랑](../../creatures/quil-grootslang.md)이 대신 나타난다. 알피라가 게임 끝까지 살아남으면(살인 사건 전에 기절시켜야만 가능하다), 어둠의 충동이 손을 거두었음을 알아차리고 자신을 살려 준 것에 고마워한다.
  - [에델 아주머니](../../creatures/auntie-ethel.md)와 싸우는 두 경우 모두 에델의 가면 하인을 기절시킬 수 있으며, 에델이 죽은 뒤 긴 휴식을 하고 나면 이들이 에델의 지배에서 벗어난 모습을 볼 수 있다.
  - 티플링 난민 편에 서면서도 [민타라](../../creatures/minthara.md)를 기절시켜 영입할 수 있다. 이렇게 하면 민타라가 [문라이즈 탑](../../locations/moonrise-towers.md)에 나타나 영입할 수 있게 되며, 파티는 [난민 구하기](../../quests/save-the-refugees.md)도 완료할 수 있다.
  - [케스크](../../creatures/kethk.md)가 [바를](../../creatures/varrl.md)을 죽이라고 요구하면, 플레이어 캐릭터는 바를을 기절시켜 살려 줄 수 있다. 그러면 바를은 교실 밖으로 끌려 나간 뒤 치유받을 수 있다.
  - [마커스](../../creatures/marcus-falgor.md)와 그의 임프들은 [최후의 빛 여관](../../locations/last-light-inn.md)에서 [이소벨](../../creatures/isobel.md)을 붙잡으려 할 때 항상 이소벨을 기절시키려 한다. 납치를 도우면 [케더릭](../../creatures/ketheric-thorm.md)은 이소벨을 데려와 준 것에 고마워하며, 플레이어 캐릭터는 절대자에게 보상을 받을 수 있다. 하지만 이소벨이 죽으면 케더릭은 크게 분노해 벌로 파티를 절대자에게 보낸다.
  - 하수도에서 [민스크](../../creatures/minsc.md)와 싸울 때는, 민스크를 영입하고 [자헤이라](../../creatures/jaheira.md)가 파티를 영영 떠나는 것을 막으려면 그를 기절시켜야 한다.
  - [에델 아주머니](../../creatures/auntie-ethel.md)의 배 속에 [반라](../../creatures/vanra-bergauz.md)가 있는 동안에는, 플레이어 캐릭터가 미리 에델에게 [해그의 파멸](../../items/consumables/hags-bane.md)을 던지지 않았다면 에델을 죽일 때 반라도 함께 죽는다. 그 대신 에델을 기절시켜도 반라를 구할 수 있는데, 이 경우 플레이어 캐릭터가 에델의 배를 갈라 갇혀 있던 아이를 꺼낼 수 있다.
  - [희망의 집](../../locations/house-of-hope.md)에서 [라파엘](../../creatures/raphael.md)과 싸울 때 [코릴라](../../creatures/korrilla-hearthflame.md)를 죽이지 않고 기절시키면, [호프](../../creatures/hope.md)가 코릴라를 살려 준 플레이어 캐릭터에게 고마워한다.
