---
id: surprised
title_en: Surprised
title_ko: 기습당함
translation: {status: draft, translator: fable, glossary: 0.5-draft}
section: conditions
source_url: https://bg3.wiki/wiki/Surprised
source_revision: 445480
source_lastmod: '2026-11-28T13:54:32Z'
retrieved: '2026-12-01'
license: 'CC BY-NC-SA 4.0 (source: bg3.wiki contributors)'
wiki_categories:
- Has stack ID
- No status groups
- Has tick type
- No stack type
- No stack priority
- Has status properties
- Gameplay mechanics
- Conditions
uids:
- SURPRISED
- SURPRISED
---

# 기습당함 (Surprised)

**기습당함**

- [행동](../core-rules/resources.md)이나 [반응](../core-rules/resources.md)을 할 수 없다.

## 기술 정보

UID

`SURPRISED`

[중첩 ID](../core-rules/conditions.md): `SURPRISED`

[지속 시간 감소](../core-rules/conditions.md): 라운드 종료 시

[추가 속성](../core-rules/conditions.md): [OverheadOnTurn](technical/status-properties-overheadonturn.md)

## 기습당함의 출처

기습당함은 전투 첫 라운드 동안 [크리처](../lists/list-of-creature-types.md)에게 영향을 줄 수 있는 특수한 [상태](../core-rules/conditions.md)이다.

## 개요

전투에서 한쪽이 상대편을 알아차리지 못하고 있으면 *기습당할* 수 있다. *기습당한* 크리처는 전투 한 라운드 동안 [행동](../core-rules/resources.md)이나 [반응](../core-rules/resources.md)을 전혀 할 수 없다. [경계](../features/passive/alert.md) 특성이나 [야성의 본능](../features/passive/feral-instinct.md) 특성, 또는 특정 아이템([경계의 영약](../items/consumables/elixir-of-vigilance.md) 등)을 가진 크리처는 *기습당하지* 않는다.

일부 전투, 특히 게임 내 컷신 이후에 벌어지는 전투는 파티가 항상 기습당하도록 설정되어 있다. 이런 전투는 대개 앞서 말한 특성을 활용하거나, 전투를 촉발하기 전에 [투명](invisible.md) 같은 상태를 얻거나 [어둠](../spells/level-2/darkness.md) 같은 주문으로 만든 심하게 가려진 구역에 숨어서 대응할 수 있다.

## 적을 기습하는 방법

적을 기습하는 핵심은 시야이다. 적은 자신을 기습하는 캐릭터에 대해 막힘 없는 시야를 확보하고 있어야 한다. 그렇지 않으면 적은 그 캐릭터를 수색하기 시작하며, 캐릭터를 찾아내 전투를 시작하더라도 기습당하지 *않는다*.

이 때문에 적 무리를 기습하는 일은 까다롭고 직관에 어긋날 수 있다. 다음과 같은 예방 조치가 도움이 될 수 있다.

1. [숨기](../features/actions/hide.md)를 사용해 펫을 포함한 파티 *전원*을 은신 상태로 만든다.
2. 펫을 포함해 파티의 그룹을 해제한 다음, 파티원 한 명을 매복자로 골라 기습을 촉발할 위치로 이동시킨다.
3. 매복자가 적의 시야 원뿔 바깥에서 접근하는 동안 다른 파티원과 펫은 어느 정도 떨어진 곳에 둔다. [가려지지 않은 구역](clear-area.md)에서 시야 원뿔을 가로지르면 즉시 발각되지만, [약간 가려짐](lightly-obscured.md) 또는 [심하게 가려짐](heavily-obscured.md) 상태라면 적의 [포착](../core-rules/skills/perception.md) 판정에 맞서 [은신](../core-rules/skills/stealth.md) 굴림에 성공해야 한다. 굴림에 성공하면 적은 캐릭터를 알아차리지 못하지만, 실패하면 적은 기습당하지 않은 채로 전투를 시작한다.
4. 매복자는 *반드시* 적의 시야 안에서 전투를 시작해야 한다. 그렇게 하면 적은 기습당할 것이다. 그러나 시야 밖에 있으면 적은 그 파티원을 수색하기 시작하며, 찾아내 전투를 시작하더라도 기습당하지 *않는다*.
5. 전투를 시작하는 방식이 중요하다. 다음은 몇 가지 요점이다(다만 검증이 철저하게 이루어지지는 않았다).
  1. 근접 공격은 항상 통한다.
  2. 근접 거리에서 하는 원거리 공격은 항상 통한다.
  3. 주문 공격 규칙은 버그가 있거나 복잡하다. 주문 공격은 근접 거리에서는 거의 항상 통하고, 근접 거리가 아닐 때는 그보다 조금 덜 통한다. 다음 예시들이 이런 불일치를 보여 준다.
    1. [섬뜩한 파동](../spells/level-0/eldritch-blast.md)(명중 굴림)은 근접 거리와 비근접 거리 모두에서 통한다.
    2. [화염구](../spells/level-3/fireball.md)(민첩 내성 굴림)는 근접 거리에서는 통하지만 비근접 거리에서는 통하지 않는다.
    3. [공포](../spells/level-3/fear.md)(지혜 내성 굴림)는 근접 거리와 비근접 거리 모두에서 통한다.
    4. [마법 화살](../spells/level-1/magic-missile.md)(명중 굴림 없음)은 근접 거리와 비근접 거리 어느 쪽에서도 통하지 않는다.
    5. [마녀의 화살](../spells/level-1/witch-bolt.md)(명중 굴림)은 근접 거리에서는 통하지만 비근접 거리에서는 통하지 않는다.
  4. 공격 유형(근접, 원거리, 주문)이 통하는 경우라면 명중했는지 빗나갔는지는 상관없다.
  5. [수류탄](../items/consumables/grenades.md)은 적을 직접 맞히더라도 통하지 않는다.
  6. [매복](ambushing.md) 중인 적에게는 적이 파티를 발견하지 못한 한 수류탄을 포함한 모든 유형의 공격이 통한다. [포착](../core-rules/skills/perception.md) 판정에 실패한 뒤, 나중에 적이 있는 것으로 드러날 현재 비어 있는 위치를 공격하는 경우에도 마찬가지이다.
6. 적이 기습당한 뒤에는 나머지 파티원을 이동시켜 전투에 합류시킬 수 있다. 이들은 적의 시야 원뿔에 들어가거나 적을 공격하면 전투에 끌려 들어간다.

캐릭터의 은신이 충분히 높으면, 아군이 멀리서 공격받아 죽어 가는 동안에도 적이 그 캐릭터를 알아차리지 못하는 경우가 있다. 시전하는 파티원이 계속 숨어 있는 한 [화염구](../spells/level-3/fireball.md) 같은 효과 범위 주문으로도 가능하다. 적은 그 파티원을 필사적으로 찾아 뛰어다니지만 찾아내지 못한다. 높은 [민첩](../core-rules/abilities/dexterity.md) 수치, 은신에 대한 [숙련](../core-rules/proficiency.md)과 [전문화](../core-rules/proficiency.md), 민첩 또는 은신 판정에 대한 [이점](../core-rules/advantage.md), 그리고 [흔적 없는 이동](../spells/level-2/pass-without-trace.md) 같은 특정 주문과 능력으로 이를 달성할 수 있다.

### 투명 상태에서 기습당함 유발하기

적을 기습하는 가장 확실한 방법은 투명 상태가 되어 공격하는 것이다. 이 투명은 어떤 출처에서 얻은 것이든 상관없다(예: [투명 물약](../items/consumables/potion-of-invisibility.md), [투명](../spells/level-2/invisibility-spell.md), [상급 투명](../spells/level-4/greater-invisibility.md), [멘조베란잔의 그림자](../equipment/headwear/shadow-of-menzoberranzan.md)). 펫인 [쿼짓](../creatures/quasit.md)과 [임프](../races/imp.md)도 통하며, [야생 변신: 표범](../features/actions/wild-shape-panther.md)도 마찬가지이다.

## 기습당하는 참가자가 있는 전투 목록

### 1막

- [수풀이 우거진 폐허 식당](../locations/overgrown-ruins.md)에 몰래 들어가면 [안돈](../creatures/andorn.md)이 기습당한다.
- [나디라](../creatures/nadira.md)에게 다가가면 그녀를 매복 공격하려던 [버그베어 암살자](../creatures/bugbear-assassin.md)가 기습당한다.
- [약제사의 지하실](../locations/apothecarys-cellar.md) 안쪽 동굴에 있는 특정 관들과 상호작용하면 [민첩한 수호자](../creatures/agile-guardian.md)가 튀어나와 파티를 기습한다.
- [라이즌 로드](../locations/the-risen-road.md)에 있는 배가 부푼 [하이에나](../races/hyena.md)들을 공격하면 하이에나들이 기습당한다.
- [언더다크](../locations/underdark.md)에서 [석화된 전장](../locations/underdark.md)에 다가가면 [스펙테이터](../creatures/spectator.md)와 전투가 시작되며, 이때 나오는 컷신으로 인해 파티원들이 기습당한다.
- [언더다크 해변](../locations/underdark.md)에 다가가면 두에르가와 대화가 시작된다. 즉시 공격하면 해변의 모든 두에르가가 기습당한다. [게크 콜](../creatures/gekh-coal.md)이 불려 와 적대적으로 돌아서면 대신 파티원들이 기습당한다.
- [그림포지](../locations/grymforge.md)에서 [미믹](../creatures/mimic.md) 세 마리는 변장한 형태일 때 상호작용하면 공격 시 항상 파티원들이 기습당한다. 멀리서 공격하면 기습당하지 않고 전투가 시작된다.
- [아다만틴 대장간](../locations/adamantine-forge-location.md)에서 가장 가까운 미스릴 광맥에 다가가면 [마그마 메핏](../creatures/magma-mephit.md)들이 파티원들을 기습한다.

### 2막

- [그림자 저주를 받은 땅](../locations/shadow-cursed-lands.md)에서는 [황폐](../creatures/blight-race.md)와 마주치는 세 곳의 전투에서 너무 가까이 다가가면 파티원들이 기습당할 수 있다.
- [문라이즈 탑](../locations/moonrise-towers.md)에서 [미믹](../creatures/mimic.md)은 변장한 형태일 때 상호작용하면 공격 시 항상 파티원들이 기습당한다. 멀리서 공격하면 기습당하지 않고 전투가 시작된다.
- [폐허가 된 전장](../locations/ruined-battlefield.md)의 X: -43 Y: 7에서 마주치는 [미젤](../races/meazel.md)들은 난이도 18 포착 판정을 통과하지 못하면 파티를 기습한다.

### 3막

- [최후의 날 서커스](../locations/circus-of-the-last-days.md)에서 "[드리블스](../creatures/dribbles.md)"의 공연이 끝날 때, 수동 [포착](../core-rules/skills/perception.md) 판정으로 매복을 알아차리지 못하면 파티원들이 기습당한다. 알아차린 경우에는 대신 매복자들이 기습당한다.
- [하이 하퍼](../quests/the-high-harper.md) 퀘스트 중 [엔사를의 지하실](../locations/danthelons-dancing-axe.md)에서 하퍼로 가장한 [도플갱어](../races/doppelganger.md) 무리에게 말을 걸 수 있다. 대화 판정과 선택지의 조합에 따라 파티원들 또는 매복자들 중 한쪽이 기습당할 수 있다.
