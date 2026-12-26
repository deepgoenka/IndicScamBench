# Initial Error Analysis: Baseline 3 (Fine-tuned XLM-RoBERTa-base)

Phase 5 exit criterion (`docs/PROJECT_PLAN.md` §16) / light version of the
§10.5 error-analysis checklist. Based on 8,424 validation rows and
their predictions from `baseline_xlmr.py`
(`data/interim/baseline_xlmr_validation_predictions.csv`).

- False positives (benign messages predicted as scam): **80** (0.95% of validation)
- False negatives (scam messages predicted as benign): **59** (0.70% of validation)

## False positives by language

language
English     77
Hindi        2
Hinglish     1

## False negatives by language

language
English     58
Hinglish     1

## 15 false positives the model was most confident about

These are benign messages the model was *most sure* were scams (highest
`prob_scam`) — the most informative failures to look at, since
low-confidence errors are less concerning than confident ones.

- `ISC_053772` [English, prob_scam=1.000] "there is only one sale for kidsthe great ruff kids winter saleand its back get everything for upto  less hurry  block c maurya lok patna call"
- `ISC_053192` [English, prob_scam=1.000] "Hi I am Amazon new open Amazon store in university building back site 1st floor shop no 107 come an collect your parcel time 11 too 3 delivery and return pickup all so near by (HP world) happy morning"
- `ISC_053983` [English, prob_scam=0.999] "because we love you  get flat  off loreal makeup for  minutes on th feb  nykaa subscribe for exclusive access now httpgooglafivsj tc"
- `ISC_080101` [English, prob_scam=0.999] "Dear Customer,
Sell your car at a great price

Get instant payment & free RC transfer

Call: 9999844169
Or
Click: bit.ly/3JNjN2i
-CARS24"
- `ISC_064034` [English, prob_scam=0.999] "saree ka jhula dalna hai get ur drill ing kit to put nails in wall why is your phone off"
- `ISC_009274` [English, prob_scam=0.999] "CONGRATULATIONS! You won the lottery. Your friend Daniel wants to connect with you. Both of you can redeem the prize when you APPLY HERE: offer.1nuniyaz25qx.co "
- `ISC_005600` [English, prob_scam=0.999] " 5 MB free data valid till 2014-09-11 you have 10 MB free data valid till 2014-09-11"
- `ISC_005611` [English, prob_scam=0.999] " have 5 MB free data valid till 2014-08-19 you have 10 MB free data valid till 2014-08-19"
- `ISC_009753` [English, prob_scam=0.999] "Hi, Mobile no.  8623458765 has added you in their contact list on www.fullonsms.com It s a great place to send free sms to people For more visit fullonsms.com"
- `ISC_020535` [English, prob_scam=0.999] "i call u but your phone not reachable i am working election work tour i see u this month th and delivery your photo my personal phone number is not use in day time so your call is not attend me i call"
- `ISC_064116` [English, prob_scam=0.999] "haan quiz hua ques from the sample set tf answer  are false  am nt sure of q mcq answers need  recognition forgot working env no dissatisfaction dissatisfaction dont remember but its easy"
- `ISC_009135` [English, prob_scam=0.999] "Simple return of 45$ when you submit easy info. http://addressknowing.digital/UOCLWkls"
- `ISC_039571` [English, prob_scam=0.999] "send me following reports  garware wall call no  dated   garware wall call no  dated  "
- `ISC_008421` [English, prob_scam=0.998] "Dear Customer  Your airtime purchase via USSD failed  because of Account Number mismatch.  Please try again from a registered mobile no.     "
- `ISC_005925` [English, prob_scam=0.998] "Compliments of the season!! Enjoy free Internet from Airtel on Free Zone powered by Google Click http://g.co/freezone NOW to enjoy (No data charges apply)       "

## 15 false negatives the model was most confident about

These are scam messages the model was *most sure* were benign (lowest
`prob_scam`) — i.e. the model's real predicted P(scam) for each, not
inverted or adjusted in any way.

- `ISC_032150` [English, prob_scam=0.000] " vivek kumar shaw i was telling no  but he emotionally blackmailed me p"
- `ISC_008954` [English, prob_scam=0.000] "Teamvier. Id: 531 812 529. Password: 8vx52q       "
- `ISC_005385` [English, prob_scam=0.000] "Ref: 448423310    24/08 21:29:15    Bonus: Dial*559*1#    Amt: N1"
- `ISC_037504` [English, prob_scam=0.000] "Hey I thnk ya forgot ur jacket here last night Lmao Want to come back X get it"
- `ISC_022989` [English, prob_scam=0.000] "| am Pat. | tried to call and left a voicemail concerning biz financing. Give me a ring back to discuss details."
- `ISC_007123` [English, prob_scam=0.000] "What is status? Its spending the money which we dont have  for the things which we dont need to show the people whom we dont know.        "
- `ISC_067442` [English, prob_scam=0.001] "Urgent? In the practice *Activate RingIn Tones,type RING & send to  <#> -Cond.apply*"
- `ISC_001385` [English, prob_scam=0.001] "For sale - arsenal dartboard. Good condition but no doubles or trebles!"
- `ISC_005320` [English, prob_scam=0.002] "No disease/plague shall come near your dwelling place; the Lord will keep you from evil at all times. For more prayers from Rhapsody of Realities"
- `ISC_048776` [English, prob_scam=0.003] "discover your fragrance perfumeordercom use code ly  get off on perfume more for rs  abv earn ptsrs on state bank debit cardtc"
- `ISC_008677` [English, prob_scam=0.003] "The video is now on Youtube and Facebook. Www.bit.ly/marriageandmathematics and I sent the phone version to ife (4mb)       "
- `ISC_006033` [English, prob_scam=0.003] "GOOD DAY TO U DIS IS TO REMIND U OF OUR FINAL YEAR DINNER PAYMENT & TO INFORM U DAT OUR T-SHIRT MEASUREMENT WILL BE TAKING ON MONDAY 18/08/14... NO ONE IS EXEMPTED...PLS PAY UP... THANKS      "
- `ISC_007428` [English, prob_scam=0.003] "Get N200 Airtime when you Call 14120 today. Hurry  It's FREE to Call                   "
- `ISC_041352` [Hinglish, prob_scam=0.003] "today i met mariowahi apna videogame wala i asked do u remember me he replied no i said kamine i have lost my whole childhood  save ur lifeo"
- `ISC_040640` [English, prob_scam=0.004] "Dear Taxpayer sars have issue a Letter of demand which require your immediate atten"

## Qualitative observations

Reading the actual examples above (not just the counts) surfaces something
worth flagging explicitly: **a handful of these "errors" look like they may
be gold-label quality issues in the source data, not genuine model
mistakes.** For example, among the high-confidence false positives,
`ISC_009274` ("CONGRATULATIONS! You won the lottery... APPLY HERE:
offer.1nuniyaz25qx.co") and `ISC_009135` ("Simple return of 45$ when you
submit easy info. http://...") both read as textbook scam templates
(lottery/prize-claim, too-good-to-be-true payout) yet are labeled benign
(`label=0`) in the dataset the model was trained and evaluated against.
Similarly, among the false negatives, `ISC_008954` ("Teamvier. Id: ...
Password: ...") matches a well-known tech-support/remote-access scam
pattern, and `ISC_040640` ("Dear Taxpayer sars have issue a Letter of
demand...") is a tax-authority impersonation phishing pattern — both are
labeled scam (`label=1`) but the model (reasonably, on the text alone)
called them benign.

**This is not a label change being made here** — per project policy,
labels are never silently altered, and this file only reports what the
*existing* canonical labels and model predictions say. It is flagged as a
candidate for a future manual label-quality spot-check, not acted on in
this pass.

Other false positives look like genuinely ambiguous spam-vs-scam boundary
cases consistent with known project limitations (e.g. `ISC_080101`, a
CARS24 car-selling promotional message, and `ISC_008421`, a legitimate
telecom USSD-failure notification) — these look like reasonable model
behavior on messages that *resemble* scam patterns (urgency, "call now",
links) without actually being fraudulent, which is exactly the
spam-vs-scam distinction the project's annotation policy is designed to
preserve.

## Caveats

- This is an *initial* pass per Phase 5's exit criteria, not the full
  robustness/category-wise evaluation planned for Phase 7 (`docs/PROJECT_PLAN.md`
  §10.3/§10.4) — no scam-category or social-engineering-tactic labels exist
  yet to break errors down further.
- Counts are on the `validation` split only; the frozen `test` split was not
  touched, per §7.2/§19.
- The qualitative observations above are illustrative spot-checks of a
  handful of examples, not a systematic label audit — drawing firm
  conclusions from them would require a dedicated manual review pass.
