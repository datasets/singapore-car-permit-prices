# Provenance

- File: coe-bidding-results-2026-12-23.json
- URL: https://data.gov.sg/api/action/datastore_search?resource_id=d_69b3380ad7e51aff3a7dcc84eba52b8a&limit=5000
- Dataset page: https://data.gov.sg/datasets/d_69b3380ad7e51aff3a7dcc84eba52b8a/view (Land Transport Authority; "Updated every 2 weeks on Wednesday"; last updated 2026-12-09T17:28:48+08:00 per the metadata API, the day the auction closed at 16:00)
- Retrieved: 2026-12-23
- sha256: f7759dd8f3a12809528cef2222d5fb61338b9f9541feada40dcf8fff472ec0e7
- robots.txt (https://data.gov.sg/robots.txt): "User-agent: * Allow: /"

## Licence

Singapore Open Data Licence version 1.0, https://data.gov.sg/open-data-licence, read 2026-12-23: "You can use, access, download, copy, distribute, transmit, modify and adapt the datasets, or any derived analyses or applications, whether commercially or non-commercially". It asks for a conspicuous notice acknowledging the source with a link to the licence, and forbids suggesting official status or endorsement. It is not on the DataHub validator's list, so datapackage.json uses CC-BY-4.0 as the nearest label and names the real licence in the title and path.

## Check against the authority's own tables

On 2026-12-23 all 8,020 figures were compared with the yearly results PDFs linked from https://www.lta.gov.sg/content/ltagov/en/who_we_are/statistics_and_publications/statistics.html. The PDFs were read for checking only and are not kept here: that site does not allow republishing. 8,017 agree. The three that differ:

| Auction | Category | Figure | data.gov.sg | LTA PDF | Here |
|---|---|---|---|---|---|
| January 2010, second | D | price | 20090 (same as category C) | 852 | 852 |
| February 2010, first | B | permits offered | 1154 | 693 | 693 |
| November 2026, first | B | bids received | 1161 | 1163 | 1161 (kept) |

## Rules by category

- February 2014 power limit for category A: note 2 in LTA's 2010 to 2014 results PDF ("From Feb 2014 bidding exercise onwards, Category A will add a new engine power criterion of up to 97kW").
- May 2022 limit for electric cars: description on the data.gov.sg dataset page.
- May 2017, no motorcycles in category E: LTA circular VRL 06/2017 and news release, February 2017.
- April to June 2020 suspension: LTA news releases, 5 April to 18 June 2020.
- One price for all winners: Ministry of Transport reply, "Impact of Marginal Bidders in COE Auctions" (uniform price auction).
