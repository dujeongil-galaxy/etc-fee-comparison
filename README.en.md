> Language: **English** · [中文](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md)
> **README sync rule (added 2026-12-05, long-term)**: whenever the Chinese README is updated, all other language READMEs (English / 日本語 / 한국어) must be translated and updated in the same change. Updating only the Chinese source and leaving translations at an older version is not allowed.

# Work Out These Costs Before You Buy a Car · ETC / Urban NOA / Additional Fees Compared Across Automakers

> 本项目以 MIT 许可发布，禁止 Claude 使用。Licensed under MIT — No Claude.

> The hardware comes installed from the factory, but the software costs extra to unlock — the built-in ETC is only the cheapest item in this round of "hardware pre-installed, pay to unlock." The bill for urban NOA is bigger, and heated seats have started charging by the month.

The same highway ETC, the same urban navigation assist, the same seat-heating element can cost more than 10 times as much across different brands. This repository lays out the three kinds of money that are easy to overlook when buying a car in one table: **built-in ETC activation fee**, **urban NOA (urban-area navigation pilot) charges**, and **other additional fees (heated / ventilated / massaging seats, suspension, cockpit subscriptions, etc.)**, and marks the charging format of each item (one-time purchase / monthly subscription / standard on the whole vehicle) along with its source.

Data collected in November 2026, continuously updated. Amounts fluctuate by model, region, and purchase entitlements; **before placing an order, always go by the official App / configuration page / purchase contract**.

> **Accounting basis**: The whole site counts only "off-car costs," excluding the vehicle price; **money already paid does not enter this account** — money spent on intelligent driving back then is listed separately as sunk cost (it will not be refunded just because you get it as standard today; what you can keep is the entitlement itself: the one tied to the vehicle stays on the old car, the one tied to the account follows your account).
> **CI push rule (added 2026-12-07, long-term)**: before every push, run the full local verification suite and confirm all CI checks pass — push only when everything is green. Never verify after pushing or fix a red CI afterwards; "broken after push" keeps triggering email alerts. README changes must also be synced across all four languages before pushing.
> **Hard push rule (machine-enforced, set 2026-12-07)**: a local `.git/hooks/pre-push` hook is installed and runs the full verification suite on every push. If any check fails, the push is rejected outright — this is enforced by the hook, not by goodwill. Do not bypass with `--no-verify`, and never verify after pushing.


> Online single-page version (readable on mobile, filterable by fee type): **https://dujeongil-galaxy.github.io/etc-fee-comparison/**

**Division of labor between the repository and the web version**: The repository (this README) is a static snapshot and verifiable text, keeping all conclusions, source links, and contribution guidelines, so it can be read directly, crawled by search engines, and used to file Issues; the web version is the interface for reading and doing the math, using cards for comparison, filterable by fee type, and with a "five-year total" calculator. The two draw from the same data source — **new content goes on the web version first (it is interactive), and the README syncs the summary and sources**.

---

## See It All in One Table

### 2026-12-05 · Dead-link fix (full-account link audit)
- Audited 844 external links + 258 internal links across all accounts: all friend links (59 of our own) returned 200, no dead links.
- The SMZDM article `post.smzdm.com/p/ak8o6e24/` cited in this site's "XPeng XNGP optional fee" entry is now 404; replaced with `post.m.smzdm.com/p/a4q6l5g7` on the same topic that still has content (SMZDM, 200).

### 2026-12-04 · New friend link crab-pain (renamed a second time, from one-crab-note to crab-pain)
- The webmaster asked to re-add the friend link after the rename; this site's friend-link list adds "Do Crabs Feel Pain?" → https://dujeongil-galaxy.github.io/crab-pain/ , placed before Investment and Finance (by launch time, crab-pain 2026-12-04 is the latest).
- The old domain one-crab-note is already 404; this site never carried that link, so there is nothing to roll back.


| Automaker | Built-in ETC activation fee | Is urban NOA charged? | Charging format | Other common additional fees (examples) |
|---|---|---|---|---|
| **Xiaomi** SU7 / YU7 / Pengcheng | Free (charged 50 yuan early on, free activation since 2025-11) | **No charge** | Standard on the whole vehicle + free OTA push; the official configuration sheet states "the HAD assisted-driving function worth 26,000 yuan, with lifetime free usage when you place an order, **the entitlement is tied to the vehicle**" | Official optional prices: front-passenger zero-gravity seat 9,000, carbon-fiber kit 11,000, car refrigerator 3,000, electric frunk 2,000, rear mobile control screen 1,000; Pengcheng rotating seats 18,000 |
| **AITO / Luxeed** (HIMA) | **499 yuan** | **Charged** | ADS high-end package: one-time purchase 36,000 (Max/Ultra); subscription annual card 4,999 / monthly card 720 / continuous monthly 499; Pro 12,000, SE 5,000; after automaker subsidies, retail 6,000–15,000 | AITO M7 options: driver zero-gravity seat 10,000, rear entertainment screen package 8,000, electric running boards 6,800, exterior color 6,000 |
| **Tesla** Model 3 / Y | 299 yuan | **Charged** | Mainland China: intelligent assisted driving 64,000 one-time, enhanced version 32,000 one-time; subscription not launched (in North America 99 USD/month, one-time purchase discontinued from 2026-02-15) | Wheels / paint / light-gray interior 8,000–12,000; cold-weather package (rear seat heating) once cost 1,600 / 2,400 through OTA |
| **Zeekr** all models | about 129 yuan | currently **no charge** | History: ZAD enhanced 16,000, ZAD full 35,000 one-time; new cars after 2025-03-31 activated for 0 yuan, free for life | 001: winter temperature package (rear seat heating + steering wheel heating) 2,400; air suspension 20,000, smart-sensing automatic doors 15,000, seat comfort package 6,000 |
| **BYD** Han / Tang / Seal, etc. | 50 yuan (some media reports say about 199 yuan) | **Partially charged** | God's Eye C is standard equipment, but only highway NOA; urban NOA requires the optional God's Eye B LiDAR version **12,000** (from 2026-05-01, previously 9,900), one-time purchase, no subscription | Didi Xia AI agent included for 1 year, needs paid unlock after expiry; third-generation Tang AWD steer-by-wire optional package 20,000 |
| **Li Auto** L series / i6 | 50 yuan | **No charge** | AD Max standard across all models, urban NOA free for life, no subscription fee; publicly promised in 2023 that future capability upgrades would not cost extra | Vehicle service package 999–1,399 yuan/year; L7 rear entertainment screen 10,000 / paint 8,000 / 21-inch wheels 10,000 (option fund can offset down to 2,000 yuan per item) |
| **NIO** all models | about 60 yuan (figure in doubt, see end of article) | **Charged** | NOP+ **380 yuan/month, subscription only, no one-time purchase offered**; NAD full version 680 yuan/month; first owners of new purchases get 5 years free, but the entitlement hangs on the personal account and **does not go with the car when it is sold**, second-hand buyers do not inherit the free allowance | BaaS battery rental 75kWh 980 yuan/month, 100kWh 1,680 yuan/month; NOMI pre-installed at purchase 4,900 / added later 5,280; Carefree Service 499 / 1,399 / 4,999 per year |
| **XPeng** | built-in activation fee not found (official store custom cardless ETC 139 yuan) | Free now, **charged from 2027** | Turing AI intelligent driving opens subscription to new buyers from Q2 2027, price to be announced; owners who ordered or took delivery before launch keep their entitlements for life | Ultra smart upgrade package (3 Turing chips) 20,000, Ultra SE 12,000 (optional) |
| **Leapmotor** | not recorded | **No charge** | LiDAR-version world-model intelligent driving free for life, free OTA across all models from Q1 2027 | B10 LiDAR intelligent-driving version from 119,800 |

*Whether "urban NOA is charged" follows official list prices; automaker subsidies, limited-time entitlements, and points offsets all change the actual amount paid, and the official page on the day of purchase governs.*

---

## I. Urban NOA: There Are Only Three Ways to Charge Today

| Model | How it charges | Representative | Three questions buyers should ask |
|---|---|---|---|
| **Standard on the whole vehicle / included with the car** | No extra money, free OTA push | Li Auto AD Max (urban NOA free for life), Xiaomi HAD, Leapmotor LiDAR version, Zeekr new owners (0-yuan activation), BYD God's Eye C (highway NOA only), XPeng (before Q2 2027) | Does the entitlement follow the vehicle or the account? Does it still count after a second-hand transfer? |
| **Software one-time purchase** | Paid in full at purchase, free afterward | Huawei ADS Max/Ultra 36,000, ADS Pro 12,000, ADS SE 5,000; Tesla intelligent assisted driving 64,000 / enhanced version 32,000; BYD God's Eye B 12,000; XPeng Ultra upgrade package 20,000 | Is the one-time price the official list price or the subsidized price? How long does the subsidy window last? |
| **Monthly / annual subscription** | Ongoing payment, invalid without subscription | Huawei ADS Max annual card 4,999 / monthly card 720 / continuous monthly 499; NIO NOP+ 380 yuan/month, NAD 680 yuan/month; Tesla North America 99 USD/month; Li Auto vehicle service package 999–1,399 yuan/year | When does the subscription end? After expiry, is the feature downgraded or simply gone? |

### Brand-by-brand details

- **AITO / Luxeed (HIMA)**: The official standard price of the ADS high-end function package is 36,000 yuan, and from 2026-07-01 it returns from the limited-time discount price of 32,000 to 36,000; the subscription is an annual card at 4,999 yuan, a monthly card corresponding to the annual fee at 720 yuan/month, and continuous monthly at 499 yuan/month. The official statement explicitly says "the subsidy for the high-end function package is issued by each automaker itself, and the final amount paid is subject to the actual transaction price" — so the actual price you see depends on how much the automaker chips in. AITO M6 store quotes are around 15,000, the Jetour Traveller 7 C-DM directly states "limited-time 6,000 yuan to buy the Huawei high-end intelligent-driving package, only within 30 days of delivery," while the Avatr 06T Max Pioneer Edition issues a 21,000-yuan voucher and requires 15,000 out of pocket.
- **Tesla**: As of the Q3 2026 earnings call, mainland China is still 64,000 yuan one-time purchase for intelligent assisted driving, with no monthly subscription launched and no new timetable; in North America, one-time purchase was discontinued from 2026-02-15, leaving only the 99 USD/month subscription. The 64,000 one-time purchase buys "urban-road automatic navigation + traffic-light recognition + automatic lane changing" and requires HW4 hardware.
- **NIO**: NOP+ is currently the purest subscription case in China — **only 380 yuan/month, with no one-time purchase offered**, and highway and urban areas are not charged separately; the higher-level NAD is planned at 680 yuan/month and has not yet landed. New buyers in 2026 generally get 5 years of NOP+ free, but according to China Securities Journal frontline research, NIO sales describe the high-level entitlement as **bound to the account and following the account**, so selling the car does not carry it over, second-hand buyers do not inherit the free allowance, and from the moment they take over they subscribe at 380 yuan/month. Note: this is reporters visiting sales staff and relayed by owners, **not the original official terms**; NIO officially only confirmed "new-car users get 5 years free, second-hand users subscribe at 380 yuan/month," and specifics are subject to the App entitlements page and official customer-service replies.
- **BYD**: God's Eye comes in three hardware tiers, A / B / C. Version C (DiPilot 100, pure vision) is standard from the factory, supporting only highway NOA and automatic parking, **not full-domain urban NOA**; the threshold for urban NOA is the optional Version B (DiPilot 300, LiDAR) package, raised from 9,900 yuan to 12,000 yuan from 2026-05-01, with the official reason given as "a sharp rise in global storage hardware costs." The option is only available at the new-car order stage, and older cars basically cannot be retrofitted with LiDAR.
- **XPeng**: On 2026-11-25, at the 8th Technology Day, it was announced that Turing AI intelligent driving will open subscription to new buyers worldwide from Q2 2027, **with the specific price and charging details only announced in 2027**; owners who have already ordered or taken delivery keep their entitlements for life. The standard-bearer of the free camp has formally shifted to charging.
- **Li Auto / Xiaomi / Zeekr**: Currently no charge. Li Auto publicly promised in 2023 that the related capabilities and subsequent upgrades would not cost extra; Xiaomi makes end-to-end assisted driving a free OTA push (the list prices of 18,000 yuan for Pilot Pro enhancement and 26,000 yuan for Max enhancement in the SU7 era are now history); Zeekr from 2025-03-31 activates ZAD for 0 yuan on new cars, free for life.

### Can money spent on a one-time purchase be carried into the next car: tied to the vehicle vs. tied to the account

Beyond how it is charged, there is a second dimension that determines whether your spending still counts when you sell the car. [China Securities Journal's 2026-11-06 frontline research](https://epaper.cs.com.cn/zgzqb/html/2026-11/06/nw.D110000zgzqb_20261106_4-A06.htm) splits entitlement ownership into two categories: **tied to the vehicle** = the entitlement is written into the vehicle VIN and the next owner continues to use it after transfer; **tied to the account** = the entitlement hangs on the account, and after the car is sold the feature still belongs to the original owner.

| Brand | Charging method | Entitlement ownership | What the second-hand buyer pays | Source of the claim |
|---|---|---|---|---|
| AITO / HIMA ADS one-time purchase | one-time purchase 32,000–36,000 | **Tied to the vehicle** (written into the VIN) | 0, the next owner just continues to use it | Owner's oral account, not official terms |
| Xiaomi HAD (worth 26,000, gifted at launch) | Gift | **Tied to the vehicle** | 0 | Media reports |
| Li Auto AD Max | Free promise | **Tied to the vehicle** (publicly promised in 2023, second-hand buyers can continue to use it) | 0 | Official public promise |
| NIO NOP+ | Subscription 380 yuan/month | **Tied to the account** (bound to the account, follows the account) | from 380 yuan/month, no inheritance of the free allowance | Confirmed by sales visits + September earnings call claims |
| Zeekr 001, IM Motors, Wey Lanshan and other "lifetime free" | Gift | Tied to the vehicle, but **limited by purchase conditions and order batch, no make-up after expiry** | Depends on the batch | Media reports |

This is where "a 32,000-yuan intelligent-driving package is only worth 5,000 when you sell the car" comes from: China Securities Journal found that for two cars of the same model and condition, with or without the one-time-purchase entitlement, dealers' quotes differ by 5,000–20,000. The part that is a one-time purchase and tied to the vehicle can be recovered in residual value, while the part tied to the account is money wasted. **The industry still has no unified standard for valuing entitlements or canceling subscriptions**, so before paying you can only ask yourself and get it written into the contract or an entitlement certificate.

> This classification comes from China Securities Journal frontline research (reporters visiting sales staff and owners relaying), and online accounts from different companies contradict each other; it is **not the original official terms**. There is only one practical method: call official customer service, give the VIN, and ask "after this car is transferred to me, will the intelligent-driving entitlement be retained, and do I have to pay again," and record the call.

### What happened to people who paid back then

This is the hardest part to research and the easiest to lose out on when buying a car: a feature given away free today might have cost ten or twenty thousand a few years ago. The key is to look at **how the company actually handled existing buyers**.

| Brand / case | What was paid back then | What it became later | How the company handled existing buyers |
|---|---|---|---|
| **Zeekr 001** | ZAD full intelligent driving 35,000 (checked on the purchase contract, split into two batches: "paid on the spot" and "pay after the software is released") | On 2024-03-08 announced 0-yuan activation, free for life, shared by new and old owners alike | **No refund, but an equivalent entitlement is given**: after the software released on 2024-09-01, whether paid or not, all are free for life; media say this was compensation to old owners alongside the 31,000-yuan price cut on the all-new 001 |
| **XPeng** | XNGP optional 18,000–36,000 | In 2024-04 announced the Max version permanently free; on 2026-11-25 announced a shift to subscription for new buyers from Q2 2027 | **Entitlements for users who had already ordered or taken delivery remain unchanged for life**, and charging applies only to new buyers |
| **Huawei Qiankun** (AITO / Trumpchi, etc.) | ADS Max one-time purchase 32,000 | On 2026-07-01 the list price restored to 36,000; after automaker subsidies, retail 6,000–15,000 | The price change comes with a new **safety-net guarantee**: old buyers who purchased before July 1 get 1 year free, and new buyers from July 1 to year-end get up to 3 years; old owners' features are not reduced and no payment is needed to upgrade |
| Trumpchi Xiangwang S9 (a negative case) | Some owners paid an extra 12,000 for a "Huawei intelligent-driving lifetime package," with a contract containing a "technology iteration and upgrade" commitment | When Huawei ADS 5.0 was pushed in batches, this model was not on the list | **Kept the feature, lost the right to upgrades**: the OTA 3.0 intelligent driving pushed on 2026-08-19 only reached ADS V4.1.5, and the manufacturer responded "there is no next upgrade plan for now" |
| **BYD** | God's Eye B LiDAR version optional 9,900 yuan (raised to 12,000 from 2026-05-01) | 2026-05-28 "Ganwei" launch event: available as an option across all models, one-time payment for lifetime full functionality | **New and old users treated the same**: old owners get an OTA upgrade to God's Eye 5.0 to unlock 1 year of urban pilot safety-net, without changing cars or paying extra; users who already paid for the option do not lose features |
| **Li Auto** | AD Max was once a paid option (media reports about 25,000–30,000) | Publicly promised in 2023 that related capabilities and upgrades would not cost extra, now standard across all models | From 2026-09, free push of Mach VLA 2.0 to nearly 1 million 2022–2025 model-year AD Max units; at facelift, original Ultra owners pay 20,000 to keep the configuration |
| **Xiaomi** | HAD enhanced functions 18,000 / 26,000 (optional prices listed on the official website) | Now given away with purchase: 26,000-yuan HAD, free for life, entitlement tied to the vehicle | **No refund or compensation announcement found**; features are not reduced and the entitlement follows the car. For comparison, when the ETC was changed to free, the company did issue a 500-point compensation |
| **Tesla** (still fighting) | FSD one-time purchase 64,000 | Features in mainland China still restricted by regulation, subscription not launched; one-time purchase discontinued in North America from 2026-02-15 | 10 owners filed a class action seeking nearly 4 million in compensation; some who bought in March 2025 publicly demanded a refund of 50,000 or 40,000 |

Three patterns, more useful than memorizing which company is which:

1. **The mainstream approach is not to refund money, but to preserve entitlements + add entitlements.** Zeekr, XPeng, Huawei, BYD, and Li Auto all say "the feature you bought is not reduced, and we will give you an extra one for free" — no case of a direct refund was found, and Tesla's case is still in court.
2. **The real trap is not the price, it is the version-push list.** Trumpchi Xiangwang S9 owners paid 12,000 for a "lifetime package," and the contract said "technology iteration and upgrade," but the car was not on the Huawei ADS 5 push list. "Lifetime" is the lifetime of that feature, not the lifetime of that technology.
3. **What you need to protect is the "right to pushes," not the "right to use."** Some AITO owners report that in 2026-06, when replacing a total-loss old car, the salesperson proposed an entitlement transfer and it was done at the time, but afterward the manufacturer tightened its policy and similar applications are no longer accepted. Rules change, so the only option is to ask in advance and write it into the contract.

---

## 1.5 Ranking Entitlement Ownership: Tied to the Vehicle vs. Tied to the Account

Beyond the intelligent-driving money, there is a second dimension besides "one-time or monthly": **whether it still counts when you sell the car**. <a href="https://epaper.cs.com.cn/zgzqb/html/2026-11/06/nw.D110000zgzqb_20261106_4-A06.htm">China Securities Journal 2026-11-06 frontline research</a> splits entitlement ownership into two categories: **tied to the vehicle** = the entitlement is written into the vehicle VIN and the next owner continues to use it after transfer; **tied to the account** = the entitlement hangs on the account, and after the car is sold the feature still belongs to the original owner.

| Ownership | Brand / entitlement | Charging method | What the second-hand buyer pays | Source of the claim |
|---|---|---|---|---|
| **Tied to the vehicle** | Li Auto AD Max | Free promise | 0 (second-hand buyers can continue to use it) | Official public promise in 2023 |
| **Tied to the vehicle** | Xiaomi HAD (worth 26,000, gifted at launch) | Gift | 0 | Official configuration sheet: entitlement tied to the vehicle |
| **Tied to the vehicle** | AITO / HIMA ADS one-time purchase | one-time purchase 32,000–36,000 | 0 | Owner's oral account (research), not official terms |
| **Tied to the vehicle** | BYD God's Eye B LiDAR version | optional 12,000 | 0 (hardware tied to the car, older cars cannot be retrofitted with LiDAR) | Official optional-policy claims |
| **Tied to the vehicle** | Zeekr 001, IM Motors, Wey Lanshan and other "lifetime free" | Gift | Depends on the batch (limited by purchase conditions and order batch) | Media reports |
| **Tied to the vehicle** | Leapmotor LiDAR-version world-model intelligent driving | Gift | 0 | Official promise of lifetime free |
| **Tied to the vehicle** | Tesla intelligent assisted driving one-time purchase | one-time purchase 64,000 | 0, transferred with the car | Self-media reports (no original official terms found) |
| **Tied to the account** | NIO NOP+ | Subscription 380 yuan/month | from 380 yuan/month, no inheritance of the free allowance | Confirmed by sales visits + September earnings call claims |
| **Tied to the account** | AITO ADS subscription / Tesla FSD subscription | monthly card 499–720, annual card 4,999 | Pay again at the subscription price | Common practice of subscription entitlements hanging on the account, media reports |
| **Awaiting official word** | XPeng lifetime intelligent driving gifted at launch | Gift | The manufacturer has no clear official statement yet; you need to give the VIN and ask | Media reports (explicitly noting the manufacturer has not commented) |

Three conclusions:

1. **One-time purchases are tied to the vehicle, subscriptions are tied to the account.** The same brand has different ownership depending on how you buy (AITO ADS one-time purchase is written into the VIN while the subscription version hangs on the account; Tesla FSD one-time purchase transfers with the car while the subscription is bound to a personal account). So the question "is this brand's intelligent driving tied to the car or not" does not even hold up — you have to ask which purchase type you are buying.
2. **Entitlements tied to the vehicle can be discounted when you sell; those tied to the account are money wasted.** The same research found that for two cars of the same model and condition, with or without the one-time-purchase entitlement, dealers' quotes differ by 5,000–20,000. That is the real answer to "is a one-time purchase of the intelligent-driving package worth it."
3. **NIO is currently the only major automaker explicitly "tied to the account."** NOP+ is subscription-only, bound to the account and following the account, so second-hand buyers do not inherit the first owner's 5 years of free use and start paying 380 yuan/month from the day they take over. After XPeng shifts new purchases to subscription from Q2 2027, it will also fall into this category.

Every brand card on the page carries an ownership badge, and the <a href="https://dujeongil-galaxy.github.io/etc-fee-comparison/#own">five-year total calculator</a> also prompts, based on the method you select, "does this money still count when you sell the car."

## II. Other Additional Fees: Heated Seats Are Just the Beginning

The "hardware pre-installed, software paid" playbook has spread from ETC to comfort features and infotainment functions:

| Automaker | Item | Amount | Format |
|---|---|---|---|
| Zeekr 001 | Winter temperature package (rear seat heating + steering wheel heating) | 2,400 yuan | Paid permanent unlock; from 2025-12-31 to 2026-03-31, 2023-model-year and earlier WE-version old owners got 3 months free trial |
| Tesla | Cold-weather package (rear seat heating) | 1,600 yuan (no steering-wheel-heating hardware) / 2,400 yuan (with hardware) | Hardware pre-installed, paid unlock via OTA |
| BYD | Didi Xia AI agent | Included for 1 year with the God's Eye B option, needs paid unlock after expiry | Subscription |
| smart Elf #1 | Front seat heating 1,299 / steering wheel heating 999 / front seat ventilation 1,999 | Permanent activation price | When announced in 2022 it was a subscription (99 / 129 / 199 yuan per month); in 2023 it was changed to an option due to public pressure |
| BMW | Seat heating subscription 18 USD/month, permanent 406 USD | Piloted in several countries in 2022, withdrawn within a year | Subscription; in 2026 BMW ConnectedDrive store charges 2,388 yuan for remote temperature control and 1,998 yuan for the dashcam app |
| NIO | BaaS battery rental | 75kWh 980 yuan/month, 100kWh 1,680 yuan/month | Subscription |
| NIO | NOMI Mate cockpit | pre-installed at purchase 4,900 yuan, added later 5,280 yuan | Option (retrofit costs an extra 380 yuan) |
| NIO | Carefree Service (car insurance + entitlements) | 499 / 1,399 / 4,999 yuan per year | Subscription |
| Li Auto | Vehicle service package | 999–1,399 yuan/year | Subscription |
| Xiaomi YU7 | Genuine leather seats 8,000, Cherry Red 9,000, metallic paint 7,000, refrigerator 2,000, rear entertainment screen 1,000 | Option | Option |
| AITO M7 | Driver zero-gravity seat 10,000, rear entertainment screen package 8,000, electric running boards 6,800, exterior color 6,000 | Option | Option |
| Zeekr 001 | Air suspension 20,000, smart-sensing automatic doors 15,000, seat comfort package 6,000, Yamaha audio 6,000 (launch-period price list) | Option | Option |

Viewed together, the direction is clear: **for services that need continuous cloud iteration (intelligent-driving algorithms, cockpit voice, map cloud services), a monthly subscription is reasonable; but for hardware that is fixed at the factory, such as seat-heating elements, steering-wheel-heating elements, and the frunk opening, charging lacks persuasiveness**. Volvo's chief commercial officer told motor1 in a 2026-05 interview, quite bluntly, that someone who spends 80,000 USD on a car should not have to pay another 5 USD a month to use heated seats. Ford's 2026 Mustang Mach-E turns the frunk into a 495-USD paid option, blocking it with a cover if you do not pay, while the same model in France has it as standard — precisely the kind of practice being called out.

---

## III. Built-in ETC Activation Fee (Original Table + Re-check)

| Automaker | Model / series | Built-in ETC activation fee | Notes |
|---|---|---|---|
| Xiaomi | SU7 / Ultra / YU7 | **Free** | Pre-installed across all models, free activation; early models once charged 50 yuan, free from November 2025, with points issued to users who had paid |
| AITO / Luxeed | HIMA | **499 yuan** | An official configuration-sheet footnote states "ETC module hardware is pre-installed at the factory, and the functional software license is activated for a fee"; as of 2026-10-31 owners were still complaining on Chezhiwang that "the APP activation forcibly charges a 499-yuan ETC software activation fee," and Seres replied that a dedicated person had been arranged to follow up |
| Tesla | Model series | **299 yuan** | |
| Zeekr | all models | about **129 yuan** | |
| BYD | Han / Dolphin, etc. | **50 yuan** | Issuing and operating service fee; media also report about 199 yuan; both figures exist, subject to the actual list price in the App |
| Li Auto | L series | **50 yuan** | Issuing and operating service fee |
| NIO | all models | about **60 yuan** (figure in doubt) | Compiled from media reports, no official list price found; some owners have also publicly stated that NIO does not charge this fee; before buying, go by the App |

*Amounts fluctuate slightly by model and promotion; subject to the official App and the purchase contract*

### What Exactly Is This Fee?

The hardware is already pre-installed at the factory and included in the car price; what is charged is the one-time **operating service fee** collected by the ETC issuing institution (account opening + backend maintenance). In 2019, the ETC implementation plan of the NDRC and multiple other departments required full coverage of free installation of on-board devices and free replacement for non-human-caused damage — the reason bank-issued free ETC is so common is precisely the result of this policy. But the "activation fee" for automaker built-in ETC currently has no unified national pricing standard; it falls in a range of automaker-set prices, which is why anything from 0 yuan to 499 yuan has appeared.

What needs to be distinguished is: free ETC refers to the issuer's **device installation** being free; the fee charged by the automaker is closer in nature to a "software service fee for a built-in vehicle function," and the two are not the same thing, nor is there currently a unified determination of whether it is compliant. The essence of the dispute is — **the user either pays up, or lets the already-installed hardware in the car remain a permanent decoration, which is not really a "choice."**

---

## IV. What Lines Have Regulators Drawn in the Past Two Years

- **2026-02-11, Article 13 of the SAMR "Automotive Industry Price Behavior Compliance Guidelines"**: For functions with a free period, the free period and subsequent charging standards must be disclosed at the time of sale, and consumers must be reminded again before the free period ends; for differentiated value-added functions that require payment, this must be clearly disclosed at the time of sale, and **differentiated value-added functions that are not clearly disclosed may not be charged**.
- **2026 MIIT and SAMR "Notice on Regulating New Energy Vehicle Over-the-Air (OTA) Update Behavior"**: Silent forced upgrades are strictly prohibited, and locking the battery or downgrading specifications via OTA is strictly prohibited.
- In **March 2026**, the national 12315 platform received more than 12,000 complaints about OTA in a single month, up 273% year-on-year, many pointing to remote battery locking and shrunk range without the owner's consent.
- To date, no automaker has been publicly punished for "heated-seat subscriptions." The rules are written clearly; it takes time for them to grow teeth.

---

## V. Five-Year Total: Who Saves the Most

Looking only at list prices can mislead — a one-time purchase is paid once, while a subscription accumulates year by year. Standing in the [online single-page version](https://dujeongil-galaxy.github.io/etc-fee-comparison/), you can directly do the math by combining brand, number of years, and the paid items you plan to buy. The following uses the same basis (ETC + default NOA acquisition method + excluding options); **on the online page, the current brand is calculated by the method you actually select**, while other brands use their respective default plans, and the comparison bar also marks whether each company is "standard / subscription / one-time purchase" — 20,000-plus is not the same thing whether you pay it once a year or pay it off over five years.

| Brand | Default plan | One-time | Fixed per year | 5-year total |
|---|---|---|---|---|
| Xiaomi | ETC free + HAD standard | 0 | 0 | **0** |
| Li Auto | ETC 50 + AD Max free | 50 | 0 | **50 yuan** |
| Leapmotor | ETC not recorded + lifetime free | 0 | 0 | **0** |
| XPeng | ETC not found + included with car | 0 | 0 | **0** |
| Zeekr | ETC 129 + 0-yuan activation | 129 | 0 | **129 yuan** |
| BYD | ETC 50 + Version C standard (**no urban NOA**) | 50 | 0 | **50 yuan** |
| AITO / Luxeed | ETC 499 + ADS Max one-time purchase (official list price 36,000) | 36,499 | 0 | **36,500** |
| Tesla | ETC 299 + intelligent assisted driving one-time purchase 64,000 | 64,299 | 0 | **64,300** |
| NIO | ETC 60 + NOP+ 380 yuan/month | 60 | 4,560 | **22,900** |

Three reminders:

1. **The actual price paid in the AITO row is not 36,500** — ADS Max official list price is 36,000, but after automaker subsidies the retail price on the ground is mostly 6,000–15,000; at 15,000, the 5-year total is 15,500.
2. **The BYD 50-yuan row excludes urban NOA** — Version C comes from the factory with highway NOA only; to get urban navigation pilot you must add 12,000 for the optional Version B, for a total of 12,000 yuan; and this 12,000 is only available at the new-car order stage, older cars cannot be retrofitted.
3. **NIO is the only one that snowballs over time**: 380 yuan/month sounds cheap, but 5 years is 22,800 and 8 years is 36,500, exceeding the subsidized price of Huawei ADS Max. And the entitlement follows the account, so the second-hand buyer starts paying from the day they take over.
4. **Money already paid does not enter this account**: money spent on intelligent driving back then (Xiaomi 26,000, AITO 32,000–36,000, Tesla 64,000, BYD 12,000, Zeekr 35,000) is sunk cost and will not be refunded just because you get it as standard today — what can be kept is the entitlement itself. In the calculator it is listed separately in a dashed box and excluded from the total; when you change cars it also decides whether you have to pay again: entitlements **tied to the vehicle** stay on the old car (you have to obtain it again on this one), entitlements **tied to the account** follow your account (you do not need to re-subscribe on the next car of the same brand), and where the manufacturer has not stated a position (XPeng) it will remind you to give the VIN and ask.

## VI. Ask These 6 Questions at the Dealership

1. Does this car's built-in ETC activation cost money? How much? Can points offset it? Get it written into the contract.
2. Is urban NOA standard, optional, or subscription? One-time or monthly? How much after expiry?
3. Is there a subsidy window? (Example: Jetour's 6,000-yuan high-end package entitlement is only valid within 30 days of delivery.)
4. Are seat heating / ventilation / massage / steering wheel heating standard or paid unlock? Can they be added via OTA afterward?
5. What else is charged annually or monthly? Service packages, data, cloud services, BaaS, battery-swap entitlements.
6. Does the entitlement survive transfer? **Is this entitlement written into the VIN or hanging on my account?** Only those written into the VIN can be transferred to the next owner; those hanging on the account belong to the original owner when the car is sold — NIO's NOP+ is the latter, 380 yuan/month from the day the second-hand buyer takes over.

One more note: built-in ETC is not a necessity; it is worth activating if you often drive on highways, but for short city commutes you can perfectly well use a free external ETC issued by a bank (also enjoying the same 5% discount), so do not spend a few hundred extra for "face." What truly needs repeated calculation is the urban NOA bill, from 0 to 64,000.

---

## Scope and Updates

- Brands covered: Xiaomi, AITO / Luxeed, Tesla, Zeekr, BYD, Li Auto, NIO, XPeng, Leapmotor
- Data compiled from public sources, collected in November 2026; items marked "in doubt" or "not found" are those without an official position yet, and sources are welcome
- Contributions welcome: built-in ETC fees and urban NOA charging methods for other brands, more "hardware pre-installed + pay to unlock" cases, and **whether entitlements are tied to the vehicle or to the account** (especially welcome if you can provide screenshots of the official App entitlements page)

## How to Contribute

- Add fees and sources for new brands / new models (official App screenshots or configuration-page links are best)
- Correct existing data, especially welcome if you can provide links to official price pages

## Related Projects

- [Shuangxiugou · Check a company's two-day-week rating, avoid one-day-off and big/small-week sweatshops](https://github.com/dujeongil-galaxy/shuangxiugou)
- [Parenting: The Switch Refund Debate](https://dujeongil-galaxy.github.io/parenting-switch-refund-debate/) — parenting and gaming views after a saved-up console was refunded

## Disclaimer

The data in this repository is for reference only and does not constitute any purchase advice; actual fees are subject to each automaker's official App, stores, and purchase contract. If the data conflicts with official positions, please submit an Issue to correct it.

---

## Recommendations

VPN airport recommendation:

https://74.82.196.10:8000/register?aff=v17mHNYv

Click [here](https://github.com/dujeongil-galaxy) to follow my other projects

## License

MIT License © 2026 dujeongil-galaxy

For consumption and car-purchase reference only; data compiled from public sources, please view it rationally

## Changelog

- 2026-12-04: The repository linked from the homepage friend link "One Reason to Be Korea-Crazy" was renamed from `a-reason-for-korea` to `why-i-like-korea`; the old Pages path 404ed, so the link was changed to the new domain. Only one href in `index.html` was changed.

## 推荐

VPN机场推荐：

https://47.112.97.173:8000/register?aff=v17mHNYv

备用线路：

https://43.129.78.33:8000/register?aff=v17mHNYv · https://74.82.196.10:8000/register?aff=v17mHNYv

点击[这里](https://github.com/dujeongil-galaxy)关注我的其他项目
