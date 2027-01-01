# 프로젝트 현황 및 기술 구조

기준일: 2027-01-01 (KST). 기준 커밋: [0c362c2](https://github.com/hotdeal-note/hotdeal-note.github.io/commit/0c362c2a42315b52410ee4565d805e3d9a056ef3). 데이터와 설정은 이후 변경될 수 있다.

## 운영 목적
핫딜노트는 여러 쇼핑몰에서 발견한 할인 상품을 한곳에 정리하고, 실제 확인한 가격과 구성·단위 가격·지난 관측값을 비교해 구매 판단을 돕는 서비스다. 단순 제휴 링크 모음보다 비교 정보와 누적 가격 이력이 차별점이다.

### 사용자와 운영 방향
- 한국어 사용자를 대상으로 현재 핫딜과 생활·주방·가전 꿀템을 구분한다.
- 가격 기록이 쌓일수록 상품을 다시 구매할 때 참고할 가치가 높아지도록 종료된 딜도 보존한다.
- 운영 부담이 큰 수동 홍보에만 의존하지 않고, 검색 유입과 반복 방문을 늘리는 방향을 우선한다.
- 제휴 수익화는 공식 권한·정확한 가격 정보·사용자 신뢰라는 조건 안에서 진행한다. 광고 클릭이나 매출보다 정보의 신뢰성을 우선한다.

## 기술 구조
| 경로 | 현재 역할 |
| --- | --- |
| [index.html](../../index.html) | 단일 정적 HTML/CSS/JS 앱. 목록, 검색, 탭, 상세, 가격 그래프, 메타태그 |
| [deals.json](../../deals.json) | 공개 발행 딜. 사이트 프런트엔드가 fetch로 읽는 데이터 |
| [candidates.json](../../candidates.json) | 커뮤니티 수집 후보 및 검수 상태 |
| [data/price-history.json](../../data/price-history.json) | 수집기 후보 글 ID 기준의 최저·마지막 관측가 기록 |
| [data/candidates-expired.json](../../data/candidates-expired.json) | 만료 후보 보관 데이터(별도 파일 존재; 현재 클라우드 수집기 자체의 자동 아카이빙 동작이라고 단정하지 않음) |
| [scripts/cloud_collect.py](../../scripts/cloud_collect.py) | 표준 라이브러리 파이썬 수집/필터/병합 |
| [.github/workflows/collect-hotdeals.yml](../../.github/workflows/collect-hotdeals.yml) | 30분 주기 후보 수집 및 변경 커밋 |
| downloads/ | 상품 이미지 파일 |
| guide/ | 검색 유입용 정적 쇼핑 가이드 3개 |
| [sitemap.xml](../../sitemap.xml), [robots.txt](../../robots.txt) | 검색엔진 탐색 설정 |
| .nojekyll, Google 인증 HTML | GitHub Pages 정적 배포 및 Search Console 소유권 확인 |

호스팅: 공개 GitHub Pages, 기본 브랜치 main. 서버·DB가 별도로 확인되지 않았다. Chart.js CDN(4.4.1) 사용, 로딩 실패 시 CSS 대체 차트. 현재 앱은 deals.json을 로드한 후 브라우저에서 렌더링한다. 홈페이지의 초기 HTML에는 기본 설명과 탐색 링크가 있다.

## 주요 기능 및 URL
| URL | 기능 |
| --- | --- |
| https://hotdeal-note.github.io/ | 최신 활성 핫딜 목록 |
| https://hotdeal-note.github.io/?tab=kkultem | 생활용품·주방·가전·디지털 등 꿀템 필터 |
| https://hotdeal-note.github.io/?past=1 | 종료된 딜 가격 기록 |
| https://hotdeal-note.github.io/?id=pulmuone-natto-30 | 예시 상품 상세 및 과거 기록 |
| /?q=검색어 | 상품명·쇼핑몰·카테고리·브랜드 키워드 검색(활성/종료 모두) |

상품 카드: 이미지·쇼핑몰·가격·구성·할인 지표·가격 추이. 상세에서는 가격 확인일, 비교 정보, 가능한 경우 그래프, 출처 및 구매 링크를 제공한다. 유사 상품 가격 추이는 제목 토큰 유사도(0.68 이상), 정확히 일치하는 추출 규격, 가격 비율 0.45~2.2 조건을 사용해 이력을 모은다. 동일 상품 판정이 휴리스틱이므로 모델/규격이 다른 사례를 검수해야 한다. 일자별 관측 최저가를 사용하며 기록이 없으면 추이 정보를 만들어내지 않는다.

## 데이터 모델
deals.json: schema_version, updated_at, site, deals 배열. deal의 id(고유 식별자), title, mall, category, price 또는 effective_price/current_price, unit_price, shipping, score, status, published_at, updated_at, affiliate_url/affiliate_label/affiliate_provider/affiliate_status, source_url/source_note, reasons, history(date, price, note), image_url 등을 사용한다. 비교가·정가·할인·브랜드 등은 옵션 필드이다. 가격 파싱/표시는 effective_price → current_price → price 순이다. site.title은 이전 명칭이 남아 있으나 실제 UI의 브랜드·SEO 제목은 index.html에서 핫딜노트로 설정한다.

| 구분 | 의미 |
| --- | --- |
| active | 목록 및 구매 링크 활성 대상(가격·재고 실시간 보장은 아님) |
| ended | 종료되어 구매 비활성, 과거 관측 참고용 |
| held | 보류; 기본 목록에 표시하지 않고 직접 상세 접근 시 보류 안내/noindex |
| affiliate_status=affiliate | 검증된 제휴 링크 |
| affiliate_status=direct | 일반 판매처 링크 |
| affiliate_provider | 공급자 식별 정보, 비어 있을 수 있음 |

candidates.json: candidates 배열에는 수집 글 ID, 출처, 상품명, 가격·배송 정보, product_url, community 지표, 상태, 수집·검수일 등이 포함된다. pending → 검수 후 published / rejected / expired 등으로 관리한다. 후보와 실제 딜은 다른 데이터셋이다. history는 수집기의 후보 글 ID 데이터와 발행 상품 상세의 가격 이력이 서로 같지 않으므로 혼동하지 않는다.

## 확인 시점 스냅샷 (실시간 아님)
2027-01-01 main 기준 deals.json(updated_at 17:39 KST): 207건, active 19, ended 188, 꿀템에 해당하는 active 4. 활성 상품 affiliate 6, direct 13. candidates.json(updated_at 18:36 KST): 270건, pending 78, published 68, rejected 10, expired 114. 이 숫자는 이후 수집·발행에 따라 변하므로 성과 지표로 오인하지 않는다.

## 운영상의 제약
- 자동 수집 워크플로는 후보와 가격 이력만 커밋한다. 공개 딜 발행·제휴 승인·가격·재고 검증은 별도 프로세스이며 해당 자동 발행 구현을 확인하지 못했다.
- 공급자별 공식 링크/API 권한 및 외부 사이트 접근 가능 여부가 다르다. 최신 제공 정책을 확인한다.
- Google 색인·클릭·수익은 저장소만으로 알 수 없다. 실제 Search Console 및 필요 시 운영자가 제공하는 집계 지표 확인이 필요하다.
- 공개 저장소에는 비밀키 및 민감한 사업 자료를 두지 않는다. 문서에 있는 운영 방향은 공개 가능한 범위의 요약이다.
