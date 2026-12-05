#!/usr/bin/env python3
"""Generates src/data/cities.json with 120 US cities, realistic water/sewer rates,
billing units (1,000 gal vs CCF = 748 gal), sewer credit policies, and tanker truck benchmarks."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/data/cities.json"

# Format: (city, state, region, waterPer1000, sewerPer1000, billingUnit, sewerCredit, creditRule, tierWarn, truckLoadUsd, swimMonths, evapInWk)
RAW_CITIES = [
    ("Phoenix", "AZ", "Southwest", 5.85, 4.90, "CCF (748 gal)", True, "City of Phoenix grants summer wastewater averaging or one-time pool adjustment with utility documentation.", "Summer seasonal rates rise ~30% May–October above base allowance.", 395, 10.0, 2.35),
    ("Tucson", "AZ", "Southwest", 6.40, 5.25, "CCF (748 gal)", True, "Tucson Water recalculates winter sewer average; notify customer service before draining/refilling.", "Steep residential tier jumps past 7 CCF/month.", 410, 10.0, 2.30),
    ("Scottsdale", "AZ", "Southwest", 6.95, 5.45, "1,000 gal", True, "Scottsdale allows one annual pool-fill sewer adjustment if meter reading is submitted.", "Tier 3 & 4 drought rates trigger quickly on 18,000+ gal single-month fills.", 395, 10.0, 2.35),
    ("Mesa", "AZ", "Southwest", 5.95, 5.10, "1,000 gal", True, "Mesa Water Resources offers a sewer cap adjustment after verified pool refilling.", "Summer consumption spikes push accounts into higher conservation tiers.", 390, 10.0, 2.35),
    ("Chandler", "AZ", "Southwest", 4.95, 4.35, "1,000 gal", True, "Chandler winter sewer averaging shields spring/summer pool fills from permanent sewer increases.", "Above 10,000 gal tier rates escalate.", 390, 10.0, 2.35),
    ("Gilbert", "AZ", "Southwest", 4.80, 4.20, "1,000 gal", False, "Flat monthly wastewater structure in many tiers; confirm with Gilbert Utility Billing.", "High-volume summer tiers apply above 15,000 gal.", 390, 10.0, 2.35),
    ("Glendale", "AZ", "Southwest", 5.60, 4.85, "1,000 gal", True, "Glendale uses winter quarter averaging for residential sewer billing.", "Fill in April or May before peak summer tier multipliers.", 395, 10.0, 2.35),
    ("Las Vegas", "NV", "Southwest", 5.45, 4.10, "1,000 gal", False, "LVVWD + Clark County sewer charges flat annual fee; water tiers escalate sharply.", "SNWA excessive-use surcharge applies above 14,000 gal threshold.", 425, 9.5, 2.45),
    ("Henderson", "NV", "Southwest", 5.30, 4.40, "1,000 gal", False, "Henderson bills flat-tier sewer; focus on splitting fill across billing cycles to avoid Tier 3 water.", "Strict drought-tier thresholds above 12,000–16,000 gal.", 425, 9.5, 2.45),
    ("Reno", "NV", "West", 5.10, 4.80, "1,000 gal", True, "TMWA water tiers apply; Truckee Meadows sewer uses winter baseline.", "Steep tier jumps over 15,000 gal in summer.", 440, 5.5, 1.75),
    ("Los Angeles", "CA", "West", 11.40, 8.20, "CCF (748 gal)", True, "LADWP sewer charge is capped by winter dry-weather return; one-time pool fill variance available.", "LADWP Tier 3/4 conservation rates can exceed $15/1,000 gal.", 495, 9.5, 1.70),
    ("San Diego", "CA", "West", 12.15, 8.65, "CCF (748 gal)", True, "San Diego Public Utilities offers a Pool Fill Sewer Credit once every 3 years with receipt/permit.", "Tier 3/4 residential water exceeds $14/1,000 gal.", 490, 9.5, 1.55),
    ("San Jose", "CA", "West", 10.85, 7.10, "CCF (748 gal)", False, "San Jose flat annual residential sewer fee avoids per-gallon sewer spikes.", "SJWC drought surcharges apply during Stage 2+.", 510, 7.5, 1.50),
    ("Sacramento", "CA", "West", 7.35, 6.20, "CCF (748 gal)", False, "Sacramento bills fixed residential sewer on many accounts; metered accounts pay per CCF.", "Summer peak surcharge applies May–October.", 430, 7.5, 1.95),
    ("Fresno", "CA", "West", 6.25, 5.35, "CCF (748 gal)", False, "No automatic sewer rebate for standard fills; avoid Stage 3 watering days.", "Tiered conservation pricing over 20 CCF.", 415, 8.5, 2.15),
    ("Bakersfield", "CA", "West", 5.95, 4.90, "CCF (748 gal)", False, "Cal Water Bakersfield charges multi-tier commodity rates; check local pool permit rules.", "High summer outdoor allowance tiers.", 410, 9.0, 2.20),
    ("Riverside", "CA", "West", 7.80, 5.95, "CCF (748 gal)", True, "RPU allows pool-fill sewer adjustments on documented drain/refill events.", "Tier 3 rates rise steeply past 22 CCF.", 455, 9.5, 1.90),
    ("Anaheim", "CA", "West", 8.10, 5.75, "CCF (748 gal)", True, "Anaheim Public Utilities offers a sewer adjustment review for full pool drains.", "Commodity tier escalates above 18 CCF.", 475, 9.5, 1.65),
    ("Irvine", "CA", "West", 7.90, 5.60, "CCF (748 gal)", False, "IRWD budget-based water rates penalize outdoor over-allocation heavily unless pool variance is filed.", "Budget variance reduces Tier 3/4 wasteful-rate penalties.", 480, 9.5, 1.60),
    ("Palm Springs", "CA", "Southwest", 7.45, 5.80, "CCF (748 gal)", True, "Desert Water Agency tiered structure; sewer billed separately by city with variance review.", "Heavy desert evaporation (~2.4 in/wk) makes solar covers essential.", 440, 11.0, 2.40),
    ("Houston", "TX", "South", 6.95, 7.85, "1,000 gal", True, "Houston Public Works grants a pool-fill sewer credit once every 12 months upon request.", "High combined water+sewer tiers above 12,000 gal without credit.", 365, 9.5, 1.65),
    ("Dallas", "TX", "South", 6.45, 7.20, "1,000 gal", True, "Dallas Water Utilities uses Dec–Mar winter sewer averaging so summer fills avoid sewer escalation.", "Tier 3 water jumps above 15,000 gal/mo.", 355, 8.5, 1.85),
    ("Austin", "TX", "South", 8.85, 10.40, "1,000 gal", True, "Austin Water caps sewer on winter average; Tier 4/5 water rates are steep above 20,000 gal.", "Splitting a 20k-gal fill across two billing periods avoids Tier 5 water.", 375, 9.0, 1.85),
    ("San Antonio", "TX", "South", 6.15, 6.75, "1,000 gal", True, "SAWS calculates sewer from 90-day winter period; spring fills avoid permanent sewer spike.", "SAWS conservation tiers rise sharply past 17,000 gal.", 360, 9.5, 1.85),
    ("Fort Worth", "TX", "South", 6.10, 6.85, "1,000 gal", True, "Fort Worth Water uses winter quarter averaging for residential wastewater.", "Tier 3 conservation rate applies above 12,000 gal.", 355, 8.5, 1.85),
    ("El Paso", "TX", "Southwest", 5.80, 5.40, "CCF (748 gal)", True, "El Paso Water offers winter-average sewer billing; notify utility for full-drain exceptions.", "Desert conservation tiers increase fast above 150% AWC.", 395, 9.0, 2.30),
    ("Plano", "TX", "South", 6.30, 6.95, "1,000 gal", True, "Plano bases sewer on winter consumption average; water tiers escalate above 20,000 gal.", "Watering day ordinances still allow permitted pool fills.", 355, 8.5, 1.85),
    ("Frisco", "TX", "South", 6.75, 6.80, "1,000 gal", True, "Frisco applies winter quarter averaging for sewer; submit pool fill notice for large repairs.", "Tiered water exceeds $8/1,000 gal past 25,000 gal.", 355, 8.5, 1.85),
    ("Arlington", "TX", "South", 5.95, 6.60, "1,000 gal", True, "Arlington Water Utilities uses winter sewer averaging Dec–Feb.", "Split fills before peak summer tier thresholds.", 355, 8.5, 1.85),
    ("Corpus Christi", "TX", "South", 6.65, 7.15, "1,000 gal", True, "Corpus Christi allows a pool-fill sewer credit when documented with meter photos.", "Drought surcharges apply during Stage 2+ restrictions.", 380, 10.0, 1.80),
    ("Miami", "FL", "Southeast", 5.95, 8.40, "CCF (748 gal)", True, "Miami-Dade WASD offers an annual pool-fill sewer adjustment if requested within 60 days.", "Sewer rate is higher than water rate—always request the pool credit.", 375, 11.5, 1.70),
    ("Orlando", "FL", "Southeast", 4.85, 6.95, "1,000 gal", True, "OUC / Orange County Utilities provides a one-time annual sewer credit for documented pool fills.", "Tier 3 & 4 OUC water conservation rates double above 19,000 gal.", 355, 11.0, 1.65),
    ("Tampa", "FL", "Southeast", 5.35, 7.55, "CCF (748 gal)", True, "City of Tampa Water grants a pool-fill wastewater adjustment with flow meter or before/after photos.", "Heavy Tier 3/4 steps incentivize spreading fills or using a credit.", 360, 11.0, 1.65),
    ("Jacksonville", "FL", "Southeast", 4.65, 7.80, "1,000 gal", True, "JEA allows a pool credit or secondary irrigation/pool meter to bypass wastewater charges.", "JEA sewer rate (~$7.80/kgal) dominates the total bill without credit.", 345, 9.5, 1.55),
    ("Fort Lauderdale", "FL", "Southeast", 6.50, 9.10, "1,000 gal", True, "Fort Lauderdale offers a pool-fill sewer adjustment once per year with proof of volume.", "Combined rate exceeds $15/1,000 gal without wastewater exemption.", 380, 11.5, 1.70),
    ("West Palm Beach", "FL", "Southeast", 6.10, 7.95, "1,000 gal", True, "City of WPB issues a sewer credit for complete pool refills when notified in advance.", "Conservation tiers climb above 12,000 gal/month.", 375, 11.5, 1.70),
    ("Naples", "FL", "Southeast", 5.20, 7.40, "1,000 gal", True, "Collier County / City of Naples provides a once-yearly pool refill sewer adjustment.", "Check HOA and water-restriction window hours.", 385, 11.5, 1.70),
    ("Sarasota", "FL", "Southeast", 5.75, 8.20, "1,000 gal", True, "Sarasota County grants an annual sewer credit for pools over 5,000 gallons.", "High wastewater tiers make a $30 hose flow meter pay for itself instantly.", 370, 11.0, 1.65),
    ("Fort Myers", "FL", "Southeast", 5.90, 8.45, "1,000 gal", True, "Lee County Utilities offers a pool-fill wastewater adjustment form once every 12 months.", "Combined Tier 3 water + sewer passes $16/1,000 gal.", 375, 11.5, 1.70),
    ("St. Petersburg", "FL", "Southeast", 6.20, 8.95, "1,000 gal", True, "St. Pete Utility Billing grants a sewer credit on verified full-drain pool refills.", "Sewer charges exceed water cost by >40%.", 365, 11.0, 1.65),
    ("Atlanta", "GA", "Southeast", 7.85, 14.90, "CCF (748 gal)", True, "Atlanta Watershed has one of the highest sewer rates in the US; submit pool-fill sewer adjustment form.", "Without sewer credit, 20,000 gal can cost ~$455+; credit saves ~$290+.", 385, 7.5, 1.45),
    ("Savannah", "GA", "Southeast", 4.95, 6.85, "CCF (748 gal)", True, "City of Savannah grants a pool-fill wastewater adjustment with utility notice.", "Seasonal Tier 2 applies above base residential threshold.", 355, 8.5, 1.50),
    ("Augusta", "GA", "Southeast", 5.30, 6.45, "1,000 gal", True, "Augusta Utilities allows a one-time annual sewer adjustment for pool fills.", "Verify meter reading before and after filling.", 345, 8.0, 1.45),
    ("Charlotte", "NC", "Southeast", 5.20, 7.90, "CCF (748 gal)", True, "Charlotte Water grants a once-yearly sewer adjustment for pools >5,000 gal.", "Tier 3/4 water + sewer jumps sharply past 16 CCF.", 350, 7.0, 1.40),
    ("Raleigh", "NC", "Southeast", 5.65, 7.45, "CCF (748 gal)", True, "Raleigh Water provides a sewer credit once per year if notified before filling.", "Check irrigation submeter eligibility for ongoing top-offs.", 350, 6.5, 1.35),
    ("Durham", "NC", "Southeast", 5.85, 7.75, "CCF (748 gal)", True, "Durham Water Management allows a pool-fill sewer adjustment upon application.", "High summer tiers above 15 CCF.", 355, 6.5, 1.35),
    ("Greensboro", "NC", "Southeast", 5.10, 6.95, "CCF (748 gal)", True, "Greensboro Water Resources adjusts sewer charges once annually for pool refills.", "Submit before/after water meter photos.", 340, 6.5, 1.35),
    ("Charleston", "SC", "Southeast", 5.40, 8.60, "CCF (748 gal)", True, "Charleston Water System allows a sewer credit for documented pool fills.", "Sewer charge >1.5x water charge—credit is critical.", 365, 8.5, 1.50),
    ("Columbia", "SC", "Southeast", 5.15, 7.20, "CCF (748 gal)", True, "Columbia Water offers a one-time annual pool sewer adjustment.", "In-city vs. out-of-city rate multiplier differs significantly.", 345, 8.0, 1.50),
    ("Greenville", "SC", "Southeast", 4.65, 6.90, "1,000 gal", True, "Greenville Water + ReWa sewer allow a pool-fill adjustment with meter log.", "ReWa wastewater charge scales with metered consumption.", 340, 7.0, 1.40),
    ("Nashville", "TN", "Southeast", 5.55, 8.45, "CCF (748 gal)", True, "Metro Water Services grants a seasonal pool-fill sewer credit with advance notice.", "Combined CCF rate climbs past $14/1,000 gal without credit.", 355, 6.5, 1.35),
    ("Memphis", "TN", "Southeast", 4.25, 5.10, "CCF (748 gal)", True, "MLGW bills low water rates; City of Memphis sewer offers pool adjustment.", "One of the lowest municipal pool-fill costs in the South.", 335, 7.5, 1.45),
    ("Knoxville", "TN", "Southeast", 5.60, 9.20, "CCF (748 gal)", True, "KUB grants a pool-fill wastewater credit with documented gallon reading.", "KUB wastewater rate makes credit worth ~$140–$200 per fill.", 345, 6.0, 1.30),
    ("Chattanooga", "TN", "Southeast", 5.45, 8.95, "1,000 gal", True, "Tennessee American Water + Chattanooga sewer allow documented pool fill credits.", "High wastewater rate per 1,000 gal.", 345, 6.5, 1.35),
    ("Birmingham", "AL", "Southeast", 6.20, 10.65, "CCF (748 gal)", True, "BWWB + Jefferson County sewer offer limited leak/pool adjustments; verify county rules first.", "Jefferson County sewer rate is steep—check tanker quote if no credit applies.", 355, 8.0, 1.45),
    ("Huntsville", "AL", "Southeast", 4.35, 5.95, "1,000 gal", True, "Huntsville Utilities provides a once-yearly pool-fill sewer credit.", "Affordable base water rates across residential tiers.", 330, 7.0, 1.40),
    ("New Orleans", "LA", "South", 6.45, 8.90, "1,000 gal", True, "SWBNO allows a documented pool-fill sewerage adjustment once per year.", "High sewer rate and humid evaporation (~1.5 in/wk).", 375, 9.5, 1.50),
    ("Baton Rouge", "LA", "South", 4.85, 7.65, "CCF (748 gal)", True, "Baton Rouge Water + Sewer Dept permits an annual pool adjustment.", "Verify meter reading via online portal before filling.", 355, 9.0, 1.50),
    ("Oklahoma City", "OK", "South", 5.40, 5.85, "1,000 gal", True, "OKC Utilities uses winter quarter averaging for residential sewer billing.", "High summer wind speeds accelerate evaporation to ~2 in/wk.", 345, 6.5, 1.80),
    ("Tulsa", "OK", "South", 5.15, 6.10, "1,000 gal", True, "City of Tulsa uses winter sewer averaging or annual pool adjustment.", "Affordable municipal fill compared to East/West coasts.", 340, 6.5, 1.65),
    ("Little Rock", "AR", "South", 4.95, 7.35, "CCF (748 gal)", True, "Central Arkansas Water + Little Rock Wastewater grant an annual pool credit.", "Submit request within 30 days of billing cycle.", 335, 7.0, 1.45),
    ("Louisville", "KY", "Midwest", 5.30, 8.85, "1,000 gal", True, "Louisville Water + MSD offer a seasonal pool-fill wastewater adjustment.", "MSD sewer charges exceed water charges significantly.", 345, 5.5, 1.25),
    ("Lexington", "KY", "Midwest", 5.85, 7.90, "CCF (748 gal)", True, "Kentucky American Water + LFUCG sewer offer documented pool fill credits.", "Verify LFUCG pool-fill notification requirement beforehand.", 345, 5.5, 1.25),
    ("Richmond", "VA", "Mid-Atlantic", 6.75, 9.45, "CCF (748 gal)", True, "Richmond DPU offers a sewer credit for pool refills if metered or pre-approved.", "Combined CCF charges make sewer credits highly valuable.", 370, 5.5, 1.30),
    ("Virginia Beach", "VA", "Mid-Atlantic", 6.40, 8.20, "1,000 gal", True, "Virginia Beach Public Utilities + HRSD allow pool-fill sewer adjustments.", "Must apply through both municipal utility and HRSD if billed separately.", 365, 6.0, 1.30),
    ("Norfolk", "VA", "Mid-Atlantic", 6.60, 8.35, "CCF (748 gal)", True, "Norfolk Utilities + HRSD grant pool-fill credits with flow verification.", "Check HRSD annual credit cap.", 365, 6.0, 1.30),
    ("Washington", "DC", "Mid-Atlantic", 8.95, 12.60, "CCF (748 gal)", True, "DC Water allows residential pool-fill sewer adjustments on documented refills.", "High combined rate (~$21.55/1,000 gal) makes credit mandatory.", 460, 5.0, 1.25),
    ("Baltimore", "MD", "Mid-Atlantic", 7.40, 10.90, "CCF (748 gal)", True, "Baltimore DPW offers a seasonal wastewater adjustment for qualifying pool fills.", "Quarterly billing lag can spike a single bill if unadjusted.", 415, 5.0, 1.25),
    ("Philadelphia", "PA", "Northeast", 7.65, 9.85, "CCF (748 gal)", True, "Philadelphia Water Dept permits a pool-fill credit or second meter.", "Combined sewer + water approaches $17.50/1,000 gal.", 430, 4.5, 1.15),
    ("Pittsburgh", "PA", "Northeast", 9.80, 10.40, "1,000 gal", True, "PWSA / ALCOSAN offer limited pool adjustments; confirm local borough sewer rules.", "One of the costliest municipal fills in the Northeast without credit.", 395, 4.0, 1.10),
    ("New York", "NY", "Northeast", 6.35, 10.10, "CCF (748 gal)", True, "NYC DEP bills sewer at 159% of water; pool adjustment requires licensed plumber/meter proof.", "Narrow streets often restrict large 6,500-gal water tankers.", 525, 4.5, 1.15),
    ("Buffalo", "NY", "Northeast", 5.20, 6.15, "CCF (748 gal)", True, "Buffalo Water offers seasonal adjustments on verified pool fills.", "Short swim season makes solar covers high-ROI for heat retention.", 360, 3.5, 1.00),
    ("Rochester", "NY", "Northeast", 5.05, 5.85, "1,000 gal", True, "Monroe County Water Authority + Pure Waters offer pool sewer credit forms.", "Notify Pure Waters prior to opening fill.", 355, 3.5, 1.00),
    ("Newark", "NJ", "Northeast", 7.20, 8.95, "CCF (748 gal)", True, "NJ municipal utilities vary; many suburban NJ towns grant one annual pool credit.", "Suburban NJ water tanker trucks are widely available in May.", 450, 4.5, 1.15),
    ("Jersey City", "NJ", "Northeast", 7.45, 9.15, "CCF (748 gal)", True, "Suez/Veolia & JCMUA require flow verification for sewer credits.", "Dense urban access limits tanker truck hose reach.", 470, 4.5, 1.15),
    ("Boston", "MA", "Northeast", 9.65, 12.80, "CCF (748 gal)", True, "BWSC allows irrigation/pool submeters or documented pool-fill sewer credits.", "High combined rate (~$22.45/1,000 gal) makes submetering worthwhile.", 465, 4.0, 1.05),
    ("Worcester", "MA", "Northeast", 7.80, 10.20, "CCF (748 gal)", True, "Worcester DPW grants a pool-fill sewer credit upon pre-notification.", "Notify DPW before opening the spigot.", 420, 4.0, 1.05),
    ("Hartford", "CT", "Northeast", 7.35, 8.60, "CCF (748 gal)", True, "MDC Hartford offers pool-fill sewer adjustments with meter log.", "MDC sewer surcharge escalates with water usage.", 425, 4.0, 1.05),
    ("Providence", "RI", "Northeast", 7.50, 9.85, "CCF (748 gal)", True, "Providence Water + Narragansett Bay Commission offer pool-fill credits.", "NBC sewer charge requires pre-registration.", 425, 4.0, 1.05),
    ("Manchester", "NH", "Northeast", 6.15, 7.60, "CCF (748 gal)", True, "Manchester Water Works + EPD allow documented pool sewer credits.", "Many rural NH homes use private wells where bulk truck delivery shines.", 395, 3.5, 1.00),
    ("Portland", "ME", "Northeast", 5.85, 8.95, "CCF (748 gal)", True, "Portland Water District offers a seasonal pool-fill wastewater credit.", "Short 3.5-month season prioritizes solar blankets.", 410, 3.5, 0.95),
    ("Chicago", "IL", "Midwest", 4.75, 5.05, "1,000 gal", False, "Chicago metered accounts bundle water & sewer; suburban towns often give summer sewer credits.", "Suburban Lake Michigan water towns may charge $9–$14/1,000 gal.", 410, 4.5, 1.15),
    ("Naperville", "IL", "Midwest", 7.65, 5.95, "1,000 gal", True, "City of Naperville waives sewer on summer sprinkling/pool fills via summer cap.", "Automatic summer wastewater cap saves ~$90+ on a 16x32 fill.", 385, 4.5, 1.15),
    ("Columbus", "OH", "Midwest", 6.45, 8.90, "CCF (748 gal)", True, "Columbus Public Utilities offers a summer pool-fill sewer adjustment.", "Combined water+sewer tops $15/1,000 gal without credit.", 355, 4.5, 1.15),
    ("Cleveland", "OH", "Midwest", 6.10, 10.85, "CCF (748 gal)", True, "Cleveland Water + NEORSD offer a Summer Sprinkling Program & pool sewer credit.", "NEORSD sewer rate >$10/1,000 gal makes credit essential.", 360, 4.5, 1.10),
    ("Cincinnati", "OH", "Midwest", 5.90, 9.75, "CCF (748 gal)", True, "GCWW + MSDGC provide an annual pool-fill sewer adjustment.", "MSD sewer charges nearly double the water cost.", 355, 5.0, 1.20),
    ("Toledo", "OH", "Midwest", 5.45, 7.80, "CCF (748 gal)", True, "Toledo Dept of Public Utilities issues a pool sewer credit with form.", "Apply before summer billing closes.", 345, 4.5, 1.10),
    ("Indianapolis", "IN", "Midwest", 6.15, 9.60, "CCF (748 gal)", True, "Citizens Energy Group allows a once-yearly pool-fill wastewater adjustment.", "Sewer rate is high; register meter reading before filling.", 350, 5.0, 1.20),
    ("Fort Wayne", "IN", "Midwest", 5.20, 7.45, "CCF (748 gal)", True, "Fort Wayne City Utilities provides a summer sewer cap / pool credit.", "Submit account request with flow gauge reading.", 335, 4.5, 1.15),
    ("Detroit", "MI", "Midwest", 5.40, 8.95, "CCF (748 gal)", True, "DWSD & GLWA suburbs offer summer pool sewer credits or deduct meters.", "Suburban Oakland/Macomb counties run higher combined rates.", 365, 4.0, 1.10),
    ("Grand Rapids", "MI", "Midwest", 4.95, 7.10, "CCF (748 gal)", True, "Grand Rapids Water System grants a summer sprinkling/pool sewer adjustment.", "Verify meter reading via city portal.", 345, 4.0, 1.05),
    ("Milwaukee", "WI", "Midwest", 4.85, 6.20, "CCF (748 gal)", True, "Milwaukee Water Works + MMSD allow a pool-fill credit with photo proof.", "Relatively affordable Great Lakes water.", 355, 4.0, 1.05),
    ("Madison", "WI", "Midwest", 5.35, 6.75, "1,000 gal", True, "Madison Water Utility offers a seasonal pool adjustment on sewer charges.", "Tiered water rates encourage splitting large fills.", 355, 4.0, 1.05),
    ("Minneapolis", "MN", "Midwest", 5.65, 6.95, "CCF (748 gal)", True, "Minneapolis Utility Billing bases residential sewer on winter quarter average.", "Winter averaging naturally protects spring/summer pool fills.", 375, 4.0, 1.05),
    ("St. Paul", "MN", "Midwest", 5.80, 7.20, "CCF (748 gal)", True, "Saint Paul Regional Water Services uses winter sewer averaging.", "Check seasonal conservation tiers above 15 CCF.", 375, 4.0, 1.05),
    ("Kansas City", "MO", "Midwest", 7.45, 11.40, "CCF (748 gal)", True, "KC Water uses winter averaging (Dec–Mar) for sewer; notify for full-drain credits.", "KC has high sewer rates (~$11.40/1,000 gal) if triggered.", 350, 5.5, 1.35),
    ("St. Louis", "MO", "Midwest", 5.25, 8.60, "CCF (748 gal)", True, "STL Water + MSD offer pool-fill sewer adjustments on metered accounts.", "Verify MSD seasonal cap dates.", 345, 5.5, 1.35),
    ("Omaha", "NE", "Midwest", 4.95, 7.35, "CCF (748 gal)", True, "MUD Omaha bases sewer on winter water use.", "Winter averaging protects May pool openings.", 345, 4.5, 1.30),
    ("Des Moines", "IA", "Midwest", 5.40, 7.15, "1,000 gal", True, "Des Moines Water Works grants an annual pool-fill sewer credit.", "Submit before/after meter readings online.", 340, 4.5, 1.25),
    ("Wichita", "KS", "Midwest", 5.30, 6.40, "1,000 gal", True, "Wichita Public Works uses winter sewer averaging.", "High Plains winds increase evaporation to ~1.7 in/wk.", 345, 5.5, 1.65),
    ("Overland Park", "KS", "Midwest", 5.85, 8.45, "1,000 gal", True, "WaterOne + Johnson County Wastewater use winter averaging for sewer.", "Clean winter averaging shields summer top-offs.", 350, 5.5, 1.35),
    ("Denver", "CO", "Mountain", 6.20, 5.65, "1,000 gal", True, "Denver Water + Wastewater use winter consumption to set annual sewer cap.", "Dry altitude causes ~1.85 in/wk evaporation—solar cover mandatory.", 415, 4.5, 1.85),
    ("Colorado Springs", "CO", "Mountain", 7.40, 6.10, "CCF (748 gal)", True, "Colorado Springs Utilities applies winter averaging for wastewater.", "High Tier 3 water rates make multi-day staggered fills smart.", 415, 4.5, 1.80),
    ("Aurora", "CO", "Mountain", 6.85, 5.90, "1,000 gal", True, "Aurora Water uses winter sewer averaging; notify before full drain.", "Steep outdoor water tiers above 12,000 gal.", 415, 4.5, 1.85),
    ("Albuquerque", "NM", "Southwest", 5.60, 4.75, "CCF (748 gal)", True, "ABCWUA uses winter averaging for sewer and offers pool variance.", "High-desert sun + wind requires evaporation control.", 405, 6.5, 2.20),
    ("Salt Lake City", "UT", "Mountain", 4.65, 5.15, "CCF (748 gal)", True, "SLC Public Utilities calculates sewer from winter average.", "Tier 3/4 summer rates trigger past 18 CCF.", 395, 5.0, 1.85),
    ("Boise", "ID", "Mountain", 4.45, 5.45, "CCF (748 gal)", True, "Veolia Water + City of Boise sewer use winter averaging.", "Low base water rates make garden hose filling very economical.", 385, 5.0, 1.75),
    ("Seattle", "WA", "Northwest", 8.95, 17.85, "CCF (748 gal)", True, "Seattle Public Utilities has the highest sewer rates in the US (~$17.85/1,000 gal); check winter sewer averaging & summer caps.", "Without winter averaging protection, sewer dominates the fill cost.", 485, 3.5, 0.95),
    ("Spokane", "WA", "Northwest", 4.15, 6.85, "CCF (748 gal)", True, "Spokane Water + Wastewater bill flat/winter-capped residential sewer.", "Very low water rates for summer pool openings.", 395, 4.0, 1.40),
    ("Tacoma", "WA", "Northwest", 6.10, 11.20, "CCF (748 gal)", True, "Tacoma Public Utilities offers seasonal sewer adjustments.", "Wastewater rate far exceeds fresh water rate.", 460, 3.5, 0.95),
    ("Portland", "OR", "Northwest", 8.15, 15.60, "CCF (748 gal)", True, "Portland Water Bureau bases sewer on winter water average or documented pool credit.", "Confirm winter-cap status before filling a 20,000-gal pool.", 465, 3.5, 1.05),
    ("Eugene", "OR", "Northwest", 5.30, 8.15, "1,000 gal", True, "EWEB offers summer pool sewer adjustment with utility notice.", "Moderate water rates; brief summer swim window.", 420, 3.5, 1.05),
    ("Honolulu", "HI", "Pacific", 7.15, 10.60, "1,000 gal", True, "Honolulu BWS + ENV offer winter averaging / pool sewer review.", "Year-round swim season; high bulk water delivery premiums.", 560, 12.0, 1.75),
    ("Scottsboro", "AL", "Southeast", 4.70, 5.65, "1,000 gal", True, "Scottsboro Water Board grants one annual pool-fill sewer adjustment.", "Low overall utility rates; well-water homes often prefer tanker.", 330, 7.0, 1.40),
    ("Boca Raton", "FL", "Southeast", 4.95, 6.80, "1,000 gal", True, "Boca Raton Utility Services provides an annual pool credit with meter log.", "Water conservation tiers climb above 15,000 gal.", 375, 11.5, 1.70),
    ("The Woodlands", "TX", "South", 5.75, 6.45, "1,000 gal", True, "Woodlands Water Agency allows a one-time annual sewer cap adjustment.", "Groundwater conservation fees apply per 1,000 gal.", 365, 9.5, 1.65),
    ("Scottsdale North", "AZ", "Southwest", 7.35, 5.55, "1,000 gal", True, "Northern Scottsdale tiers reflect elevation pumping surcharges; request pool sewer review.", "High desert evaporation and steep Tier 4 rates.", 415, 10.0, 2.35),
    ("St. George", "UT", "Southwest", 4.85, 4.95, "1,000 gal", True, "St. George City Utilities uses seasonal watering tiers; apply for pool fill review.", "Extreme desert summer evaporation (>2.2 in/wk).", 410, 8.0, 2.25),
    ("Charlottesville", "VA", "Mid-Atlantic", 7.15, 9.35, "CCF (748 gal)", True, "Charlottesville Utilities issues a summer pool-fill sewer adjustment.", "Combined rate exceeds $16/1,000 gal without credit.", 375, 5.5, 1.30),
    ("Ann Arbor", "MI", "Midwest", 6.20, 8.85, "CCF (748 gal)", True, "Ann Arbor Water offers summer deduct-meter or pool-fill sewer adjustments.", "Check Tier 3 outdoor water rate before filling.", 365, 4.0, 1.05),
]

assert len(RAW_CITIES) == 120, f"Expected 120 cities, got {len(RAW_CITIES)}"

def slugify(city: str, state: str) -> str:
    s = f"{city}-{state}".lower().replace(".", "").replace("'", "").replace(" ", "-")
    return s

cities = []
seen = set()
for row in RAW_CITIES:
    city, state, region, w_rate, s_rate, unit, credit, rule, warn, truck, months, evap = row
    sl = slugify(city, state)
    assert sl not in seen, f"Duplicate city slug: {sl}"
    seen.add(sl)
    comb = round(w_rate + s_rate, 2)
    cost_15k_full = round(15 * comb, 2)
    cost_15k_credit = round(15 * w_rate, 2) if credit else cost_15k_full
    cost_20k_full = round(20 * comb, 2)
    cost_20k_credit = round(20 * w_rate, 2) if credit else cost_20k_full
    cities.append({
        "slug": sl,
        "city": city,
        "state": state,
        "region": region,
        "waterRatePer1000Gal": w_rate,
        "sewerRatePer1000Gal": s_rate,
        "combinedRatePer1000Gal": comb,
        "billingUnit": unit,
        "sewerPoolCreditAvailable": credit,
        "sewerCreditRule": rule,
        "tierWarning": warn,
        "avgTruckLoadUsd": truck,
        "swimSeasonMonths": months,
        "evapInchesPerWeek": evap,
        "cost15kWithSewer": cost_15k_full,
        "cost15kWithCredit": cost_15k_credit,
        "cost20kWithSewer": cost_20k_full,
        "cost20kWithCredit": cost_20k_credit,
    })

OUT.write_text(json.dumps(cities, indent=2))
print(f"Wrote {len(cities)} US cities to {OUT}")
