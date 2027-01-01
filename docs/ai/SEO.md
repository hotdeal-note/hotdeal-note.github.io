# 검색 유입 및 SEO 운영

기준일: 2027-01-01. [SEO 변경 커밋 b3de4b2](https://github.com/hotdeal-note/hotdeal-note.github.io/commit/b3de4b2757f30ceb71aeb8dc2e2e8cd6203d526d)

## 유입 전략
저비용·낮은 반복 운영 부담의 채널을 우선하며, 검색 기반 장기 유입과 기존 핫딜/꿀템 서비스의 직접적인 가치(과거 관측 가격, 구성·단위 가격 비교)를 강화한다. 소셜 채널(예: Threads)은 보조 유입 수단으로 검토하며 무리한 반복 게시나 스팸 대신 유용한 정보 위주로 운영한다. 구체적인 비공개 수익 자료와 채널 운영 로그는 이 공개 문서에 저장하지 않는다.

## 반영된 기술 변경
- 브랜드: 핫딜노트.
- 홈페이지 검색 제목: 오늘의 핫딜·꿀템 추천 | 가격 비교·시세 - 핫딜노트.
- 기본 HTML에 제목, 설명, Open Graph/Twitter 메타, WebSite 구조화 데이터, 설명·탐색 링크 추가.
- 자바스크립트의 updateSeo에서 일반 목록/꿀템/과거 기록/상품 상세별 title, description, OG/Twitter, canonical, robots 조정. 검색어 결과·없는 상품 ID·비공개 상태는 렌더링 후 noindex 처리. 과거 상품은 종료 및 가격 기록이라는 사실을 제목·설명과 화면에 명시.
- 탐색이 가능한 href 링크로 홈, 꿀템, 과거 딜, 상품 상세·가이드 연결. 검색어 쿼리는 색인용 랜딩으로 사용하지 않는다.
- robots.txt: 크롤링 허용 및 사이트맵 주소 포함.
- 정적 안내 페이지 3개는 JS 없이도 내용·메타·canonical을 읽을 수 있음.

### 사이트맵
https://hotdeal-note.github.io/sitemap.xml 에 아래 6개 안정적인 URL을 등록하였다.

| 페이지 | URL |
| --- | --- |
| 메인 | https://hotdeal-note.github.io/ |
| 꿀템 | https://hotdeal-note.github.io/?tab=kkultem |
| 지난 핫딜 | https://hotdeal-note.github.io/?past=1 |
| 가격 비교 | https://hotdeal-note.github.io/guide/price-comparison/ |
| 생활용품 | https://hotdeal-note.github.io/guide/household-deals/ |
| 식품·생수 | https://hotdeal-note.github.io/guide/food-deals/ |

상품 상세는 현재 렌더링된 내부 링크로 발견될 수 있다. 사이트맵에는 매번 수동 동기화해야 하는 상품 목록을 넣지 않았으며 자동 사이트맵 생성·상품별 정적 HTML은 아직 구현하지 않았다.

## Search Console 진행 상태
| 작업 | 상태·근거 |
| --- | --- |
| URL 접두어 속성 https://hotdeal-note.github.io/ | 운영자 확인 |
| HTML 소유권 검증 파일 GitHub 반영 | 2027-01-01 [커밋 0c362c2](https://github.com/hotdeal-note/hotdeal-note.github.io/commit/0c362c2a42315b52410ee4565d805e3d9a056ef3), Pages 배포 성공 확인 |
| 소유권 확인 | 운영자가 성공 화면을 확인했다고 보고 |
| sitemap.xml 제출 | 운영자가 제출 완료 화면 확인(처리/읽기 성공은 별도 확인 필요) |
| 홈페이지 색인 생성 요청 | 운영자가 완료했다고 보고 |
| 검색엔진 수집·색인·검색 노출 | 아직 결과 미확인 |
| 실제 브라우저 시각·기능 검증 | SEO 반영 시 문법·XML·내부 링크 및 DOM 모의 실행을 확인했으나 실제 브라우저 검증은 환경 제한으로 미수행 |

github.io 기본 도메인은 운영자가 DNS를 직접 관리하지 않으므로 URL 접두어 속성으로 인증했다. 확인 파일을 삭제하지 않는다. 사이트맵 제출이나 색인 요청은 검색 노출과 순위를 보장하지 않는다.

## 주간 성과 점검
Search Console(운영자 권한 필요): https://search.google.com/search-console/
1. Sitemaps의 처리 결과, 발견한 페이지 수, 오류.
2. 페이지 색인 보고서(색인됨/제외됨, 제외 사유).
3. URL 검사로 메인, 꿀템, 과거 기록, 가이드 및 일부 상품 상세의 실제 색인 가능 여부 확인.
4. 실적에서 최근 7일/28일 노출수, 클릭수, CTR, 평균 게재순위 및 검색어·페이지별 성과 확인. CTR=클릭수÷노출수×100.
5. 확인일 및 집계 기간을 남기고 이전 기간과 비교한다. 표본이 작거나 데이터가 없는 경우 수치/성공을 추정하지 않는다. 개별 검색어 노출수 합계는 전체와 차이가 날 수 있다.

권장 첫 점검 시점은 제출 약 일주일 후(일정 자동화가 설정되었다는 뜻은 아님). 새 콘텐츠·중요 변경 시 URL 검사를 활용하고, 동일 사이트맵과 동일 URL을 불필요하게 반복 제출하지 않는다. 실제 지표가 나오기 전에는 유입 예측을 사실로 표현하지 않는다.

## 다음 SEO 개선 아이디어 (미반영)
- 실제 관측 이력이 충분한 상품과 지속 검색되는 품목 중심의 유용한 랜딩 페이지. 단순 제목+링크의 대량 페이지는 피한다.
- JS 렌더링으로만 제공하는 상품 메타·본문은 검색엔진 및 소셜 미리보기의 렌더링 한계가 있다. 정적 상품/카테고리 페이지, 자동 사이트맵, canonical 일관성, 과거 기록 유지 정책을 검토한다. 현재 URL의 호환성을 보호한다.
- 사이트 속도, 외부 이미지 오류, 모바일 접근성, 검색 및 필터, 이미지 대체 텍스트를 실측해 개선한다.
- 실제 검색어 데이터에 기반한 카테고리형 가이드(생수·휴지·세제·간편식 등), 가격 계산과 구매 조건처럼 자체적 부가가치가 있는 콘텐츠를 추가한다.
- 제휴형 콘텐츠는 원본 상점 설명의 복사 대신 확인 가격·비교 근거를 명시하고, 구조화 데이터는 확인 가능한 실제 데이터만 사용한다.

## 공식 참고
- Google JavaScript SEO: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- 검색 가능한 링크: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- Google 사이트맵: https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- Google 검색 스팸 정책(제휴 콘텐츠): https://developers.google.com/search/docs/essentials/spam-policies
