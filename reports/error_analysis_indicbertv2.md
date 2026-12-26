# Error Analysis: Baseline E2 (Fine-tuned IndicBERTv2)

Phase 7 — extending error analysis (`docs/PROJECT_PLAN.md` §10.5) to
IndicBERTv2. Based on 8,424 validation rows and their predictions from
`baseline_indicbertv2.py`
(`data/interim/baseline_indicbertv2_validation_predictions.csv`).

- False positives (benign messages predicted as scam): **81** (0.96% of validation)
- False negatives (scam messages predicted as benign): **62** (0.74% of validation)

## False positives by language

language
English     78
Hindi        2
Hinglish     1

## False negatives by language

language
English     60
Hinglish     2

## 15 false positives the model was most confident about

These are benign messages the model was *most sure* were scams (highest
`prob_scam`) — the most informative failures to look at, since
low-confidence errors are less concerning than confident ones.

- `ISC_053772` [English, prob_scam=1.000] "there is only one sale for kidsthe great ruff kids winter saleand its back get everything for upto  less hurry  block c maurya lok patna call"
- `ISC_053192` [English, prob_scam=1.000] "Hi I am Amazon new open Amazon store in university building back site 1st floor shop no 107 come an collect your parcel time 11 too 3 delivery and return pickup all so near by (HP world) happy morning"
- `ISC_080101` [English, prob_scam=1.000] "Dear Customer,
Sell your car at a great price

Get instant payment & free RC transfer

Call: 9999844169
Or
Click: bit.ly/3JNjN2i
-CARS24"
- `ISC_039571` [English, prob_scam=0.999] "send me following reports  garware wall call no  dated   garware wall call no  dated  "
- `ISC_005925` [English, prob_scam=0.999] "Compliments of the season!! Enjoy free Internet from Airtel on Free Zone powered by Google Click http://g.co/freezone NOW to enjoy (No data charges apply)       "
- `ISC_005600` [English, prob_scam=0.999] " 5 MB free data valid till 2014-09-11 you have 10 MB free data valid till 2014-09-11"
- `ISC_009274` [English, prob_scam=0.999] "CONGRATULATIONS! You won the lottery. Your friend Daniel wants to connect with you. Both of you can redeem the prize when you APPLY HERE: offer.1nuniyaz25qx.co "
- `ISC_005611` [English, prob_scam=0.999] " have 5 MB free data valid till 2014-08-19 you have 10 MB free data valid till 2014-08-19"
- `ISC_046460` [English, prob_scam=0.999] "1) ABR1 and ABP22) alvin chia3) mechanical engine4) generally free since school holiday, prefer weekend, can startearliest next weekend"
- `ISC_019641` [English, prob_scam=0.999] "Your delivery have be return to your local PostOffice branch due to an unpaid parcel fee To reschedule delivery please visit"
- `ISC_010389` [English, prob_scam=0.998] "Camera - You are awarded a SiPix Digital Camera! call 09061221065 fromm landline. Delivery within 8 days"
- `ISC_064127` [English, prob_scam=0.998] "Ah crap tmr not free mum's company family day i have 1 arduino mega, 1 cmps <#> , 5 srf <#> s and 4 sets of metal china motors with me other parts not that impt i think"
- `ISC_005588` [English, prob_scam=0.998] "100% FREE credit! Dear customer  just recharge today & talk for free! Your number 7015509728 has been selected to get INSTANTLY 100% FREE airtime! Recharge NOW!"
- `ISC_008908` [English, prob_scam=0.997] "Speedtest 1.75down 0.94 up.  Telnet to port 25 no reply.       "
- `ISC_006145` [English, prob_scam=0.996] "Today is Okeyinka Yetunde's birthday. Reply to post on her Timeline or reply 1 to post "Happy Birthday!".       "

## 15 false negatives the model was most confident about

These are scam messages the model was *most sure* were benign (lowest
`prob_scam`) — i.e. the model's real predicted P(scam) for each, not
inverted or adjusted in any way.

- `ISC_005385` [English, prob_scam=0.000] "Ref: 448423310    24/08 21:29:15    Bonus: Dial*559*1#    Amt: N1"
- `ISC_037504` [English, prob_scam=0.000] "Hey I thnk ya forgot ur jacket here last night Lmao Want to come back X get it"
- `ISC_067442` [English, prob_scam=0.000] "Urgent? In the practice *Activate RingIn Tones,type RING & send to  <#> -Cond.apply*"
- `ISC_008954` [English, prob_scam=0.000] "Teamvier. Id: 531 812 529. Password: 8vx52q       "
- `ISC_022989` [English, prob_scam=0.000] "| am Pat. | tried to call and left a voicemail concerning biz financing. Give me a ring back to discuss details."
- `ISC_032150` [English, prob_scam=0.000] " vivek kumar shaw i was telling no  but he emotionally blackmailed me p"
- `ISC_046740` [English, prob_scam=0.000] "CALL ME URGENT ............... BIG MOVEMENT IN MARKET XXXXXXXXXXX"
- `ISC_007123` [English, prob_scam=0.000] "What is status? Its spending the money which we dont have  for the things which we dont need to show the people whom we dont know.        "
- `ISC_007520` [English, prob_scam=0.001] "TEXT to 131   VIEW SELECT;CHANGE SELECT <destinationCode>;                    "
- `ISC_069168` [English, prob_scam=0.002] "ur cv shortlisted technical networking trouble shooting civil electrical mechanical mrktng retailsal kkcabperkinctcontact hr  intrvw "
- `ISC_006033` [English, prob_scam=0.002] "GOOD DAY TO U DIS IS TO REMIND U OF OUR FINAL YEAR DINNER PAYMENT & TO INFORM U DAT OUR T-SHIRT MEASUREMENT WILL BE TAKING ON MONDAY 18/08/14... NO ONE IS EXEMPTED...PLS PAY UP... THANKS      "
- `ISC_048776` [English, prob_scam=0.003] "discover your fragrance perfumeordercom use code ly  get off on perfume more for rs  abv earn ptsrs on state bank debit cardtc"
- `ISC_008677` [English, prob_scam=0.003] "The video is now on Youtube and Facebook. Www.bit.ly/marriageandmathematics and I sent the phone version to ife (4mb)       "
- `ISC_026315` [English, prob_scam=0.003] "month end clearance sale on premium sunglasses  eyewear get upto  off on rayban  carrera  oakley  killer  tommy hilfiger  httpmsggdsazwjefusdgo"
- `ISC_065116` [English, prob_scam=0.004] "peppertap introductory offer on new tata coffee grand  a premium coffee experience get  off on each order offer valid till stocks last bahutaasaanhai"

## Qualitative observations

Reading the actual examples above (not just the counts) surfaces three
patterns, two of which corroborate findings already flagged for the other
two transformers and one that looks specific to IndicBERTv2.

**Cross-model-consistent gold-label candidates.** `ISC_019641` ("Your
delivery have be return to your local PostOffice branch due to an unpaid
parcel fee...", a textbook parcel-delivery phishing template) is labeled
benign here too, matching `reports/error_analysis_muril.md`. `ISC_009274`
("CONGRATULATIONS! You won the lottery...") and `ISC_080101` (a CARS24
car-selling promo) are labeled benign here as well, matching
`reports/error_analysis_xlmr.md`'s findings for XLM-RoBERTa. And
`ISC_007123` ("What is status? Its spending the money which we dont
have..." — a generic motivational quote, not scam content) is labeled scam
here too, matching the inspirational-quote-cluster finding in
`reports/error_analysis_muril.md`. Three separately fine-tuned models all
disagreeing with the same gold labels, on the same records, is stronger
evidence of a real label-quality issue than any one model's errors alone.

**A possible spam-vs-scam conflation cluster, specific to this model's
false negatives.** `ISC_026315` (a sunglasses clearance-sale promo),
`ISC_065116` (a coffee-brand introductory-offer promo), and `ISC_048776`
(a perfume discount-code promo mentioning a State Bank debit card) are all
labeled scam but read as ordinary retail/promotional spam rather than
fraud attempts — no urgency, no credential/payment request, no
impersonation. This lines up with a risk already documented in
`docs/PROJECT_STATUS.md`'s "Known data-quality issues": the project's own
policy says "do not conflate marketing/telecom notifications with scams,"
and these three look like candidate instances of exactly that conflation
in the source labels, not model errors.

**A broader false-positive net on ordinary personal/informal messages.**
Several of IndicBERTv2's highest-confidence false positives are mundane
personal texts with no promotional or scam-like framing at all —
`ISC_064127` (a casual personal message about being busy with family),
`ISC_006145` (a Facebook birthday-reminder notification), `ISC_046460`
(a personal scheduling message about availability), `ISC_039571` (a
generic work-report request), and `ISC_008908` (a raw speedtest result).
Unlike the XLM-RoBERTa/MuRIL false positives (mostly promotional templates
sharing surface features with scams), these look like the model latching
onto superficial patterns — numbers, abbreviations, informal punctuation —
in otherwise unremarkable personal SMS. This is a plausible, if
unconfirmed, genuine model weakness rather than a label issue, since none
of these texts resemble scam templates even loosely.

**This is not a label change being made here** — per project policy, labels
are never silently altered, and this file only reports what the *existing*
canonical labels and model predictions say. The cross-model-consistent
examples above are flagged as stronger candidates for a future manual
label-quality spot-check; the spam-vs-scam conflation and
personal-message false-positive observations are flagged as worth
revisiting too, but none of this is acted on in this pass.

## Caveats

- Counts are on the `validation` split only; the frozen `test` split was not
  touched, per §7.2/§19.
- Single saved prediction run, not averaged over multiple seeds.
- No scam-category or social-engineering-tactic labels exist yet to break
  errors down further (`docs/PROJECT_PLAN.md` §10.3, blocked pending new
  annotation work).
- The qualitative observations above are illustrative spot-checks of a
  handful of examples, not a systematic label audit — drawing firm
  conclusions from them would require a dedicated manual review pass.
