A new car in Singapore needs a permit won at auction, and over the 24 auctions of 2026 the permit for a small car cost S$122,000 on average. In 2019 it was S$30,000. The permit, a Certificate of Entitlement (COE), lasts ten years. This dataset has the result of every COE auction since January 2010.

## What stands out

- **The small-car permit hit its highest price since 2010 in November 2026.** It reached S$139,001 in the first auction of the month, then fell to S$115,001 by the second auction of December. In December 2018 it was S$23,568.
- **More permits have not kept the price down.** Singapore offered 15,200 small-car permits in 2023, 23,500 in 2024 and 29,800 in 2026. The average price dipped from S$95,000 to S$90,000 in 2024, then rose to S$122,000 in 2026. In 2019 slightly more, 32,800, went for a quarter of the 2026 price. (Since May 2022 more electric cars count as small.)
- **Small-car permits sometimes cost more than large-car ones again.** It happened in 7 of the 24 auctions of 2026. The last time before that was March 2020.
- **The other records since 2010:** S$150,001 for large cars and S$158,004 for the open permit (both October 2023), S$95,000 for goods vehicles and buses (July 2026) and S$13,189 for motorcycles (November 2022).

## Data

- `data/coe-auctions.csv`: one row per auction and category, normally two auctions a month. Categories are A (smaller cars), B (larger or more powerful cars), C (goods vehicles and buses), D (motorcycles) and E (open).
- `data/coe-yearly.csv`: totals and average price per year, each auction counted once.

Every winner in a category pays the same price, whatever they bid.

## Caveats

- **The line between A and B moved twice.** Until January 2014 it was engine size alone, 1,600 cc. From February 2014 category A also had a power limit of 97 kW. In May 2022 the limit for electric cars rose to 110 kW, letting more of them into A. `category_covers` gives the rule at each auction.
- **Taxis moved.** They were in category A until July 2012 and have been in E since August 2012.
- **Category E fits any vehicle**, except motorcycles since May 2017. Its price tends to follow that of large cars.
- **There were no auctions from April to June 2020**, during Covid-19.
- **Prices are not adjusted for inflation** and cover the permit alone, not the car or its taxes. Renewals of old permits are not included.
- **We corrected two slips in the source file** from the authority's own results tables: the motorcycle price in the second auction of January 2010 is S$852, not 20,090, and category B had 693 permits, not 1,154, in the first auction of February 2010.

## Source and licence

Contains information from [COE Bidding Results / Prices](https://data.gov.sg/datasets/d_69b3380ad7e51aff3a7dcc84eba52b8a/view) accessed on 23 December 2026 from the Land Transport Authority, Singapore, via data.gov.sg, made available under the terms of the [Singapore Open Data Licence version 1.0](https://data.gov.sg/open-data-licence). It allows any use, commercial included, with this credit. It is not a Creative Commons licence; our CC-BY-4.0 tag is the closest standard label. The authority does not endorse this page.

## Upkeep

Updated every auction, about twice a month; a job checks the source each Wednesday and Saturday.
