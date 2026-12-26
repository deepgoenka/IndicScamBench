# Error Analysis: Baseline E3 (Fine-tuned MuRIL-base)

Phase 7 — extending error analysis (`docs/PROJECT_PLAN.md` §10.5) to
MuRIL-base. Based on 8,424 validation rows and their predictions from
`baseline_muril.py`
(`data/interim/baseline_muril_validation_predictions.csv`).

- False positives (benign messages predicted as scam): **99** (1.18% of validation)
- False negatives (scam messages predicted as benign): **64** (0.76% of validation)

## False positives by language

language
English    98
Hindi       1

## False negatives by language

language
English     62
Hinglish     1
Hindi        1

## 15 false positives the model was most confident about

These are benign messages the model was *most sure* were scams (highest
`prob_scam`) — the most informative failures to look at, since
low-confidence errors are less concerning than confident ones.

- `ISC_053192` [English, prob_scam=0.997] "Hi I am Amazon new open Amazon store in university building back site 1st floor shop no 107 come an collect your parcel time 11 too 3 delivery and return pickup all so near by (HP world) happy morning"
- `ISC_005600` [English, prob_scam=0.996] " 5 MB free data valid till 2014-09-11 you have 10 MB free data valid till 2014-09-11"
- `ISC_005925` [English, prob_scam=0.996] "Compliments of the season!! Enjoy free Internet from Airtel on Free Zone powered by Google Click http://g.co/freezone NOW to enjoy (No data charges apply)       "
- `ISC_009753` [English, prob_scam=0.996] "Hi, Mobile no.  8623458765 has added you in their contact list on www.fullonsms.com It s a great place to send free sms to people For more visit fullonsms.com"
- `ISC_053772` [English, prob_scam=0.996] "there is only one sale for kidsthe great ruff kids winter saleand its back get everything for upto  less hurry  block c maurya lok patna call"
- `ISC_005611` [English, prob_scam=0.996] " have 5 MB free data valid till 2014-08-19 you have 10 MB free data valid till 2014-08-19"
- `ISC_008880` [English, prob_scam=0.996] "Send Etisalat 1Gb to 0809 072 8028.  Recharge pin: 465541889192224 please the person is waiting     images! Start downloads here: http://tin.bz/6FO0W Price: N20/day.    "
- `ISC_019641` [English, prob_scam=0.996] "Your delivery have be return to your local PostOffice branch due to an unpaid parcel fee To reschedule delivery please visit"
- `ISC_052114` [English, prob_scam=0.996] "We have receive your request for DND activation We respect your privacy Your request confirmation will be send to you soon X Feb"
- `ISC_066411` [English, prob_scam=0.996] "rs  localnational minutes poore  dino ke liye or rs pmin all local mobile calls poore  dino ke liyefor best offers  toll "
- `ISC_001457` [English, prob_scam=0.996] "Total video converter free download type this in google search:)"
- `ISC_050063` [English, prob_scam=0.996] "NAB ALERT Your NAB acces S will be lock if you do not Authorise your device To restore"
- `ISC_009349` [English, prob_scam=0.996] "Wednesday, September 29, 2021. 2:08 PM T-mobile subscribers/ we value your feedback shorte.be//f?$=62344?2619646 "
- `ISC_008187` [English, prob_scam=0.996] "Hi  your friend Tunde Ramadan is inviting you to chat and share pictures on 2go! Visit http://2go.com.ng to join 2go and chat to them for FREE                   "
- `ISC_077695` [English, prob_scam=0.996] "Enjoy more talktime when you recharge your Airtel line! Using your smartcash bank account, you get 100% bonus on every Airtime recharge you do. To activate, dial 939# now or click https://smartcash.on"

## 15 false negatives the model was most confident about

These are scam messages the model was *most sure* were benign (lowest
`prob_scam`) — i.e. the model's real predicted P(scam) for each, not
inverted or adjusted in any way.

- `ISC_001385` [English, prob_scam=0.001] "For sale - arsenal dartboard. Good condition but no doubles or trebles!"
- `ISC_005320` [English, prob_scam=0.001] "No disease/plague shall come near your dwelling place; the Lord will keep you from evil at all times. For more prayers from Rhapsody of Realities"
- `ISC_006623` [English, prob_scam=0.001] " more info on available data plans.You have used up your internet Bundle Browsing now costs 5k per kb.Auto renewal applies at validity.Text    "
- `ISC_006667` [English, prob_scam=0.001] "GET yours NOW!!! Call 1413 for FREE to find out..     "
- `ISC_007143` [English, prob_scam=0.001] "A small dot can stop a big sentence  but few more dots can give continuity. Every ending can be a new beginning!        "
- `ISC_007178` [English, prob_scam=0.001] "The ups and downs in life are what make us who we are. They teach us give us insight on life lessons and give us the strength we need to hold on        "
- `ISC_007123` [English, prob_scam=0.001] "What is status? Its spending the money which we dont have  for the things which we dont need to show the people whom we dont know.        "
- `ISC_006907` [English, prob_scam=0.001] "Contact with blood sweat urine &semen of infected persons/bats/monkeys transmits Ebola. Symptoms: fever vomiting diarrhea &bleeding. Wash hands always &stay alert.    "
- `ISC_007191` [English, prob_scam=0.001] "Start by doing whats necessary  then do whats possible and by the end of it  you will be doing the impossible. Never underestimate yourself!       "
- `ISC_012985` [English, prob_scam=0.001] "RoyatMvil We be unablt do deliver a parcel today Please vifit http://lsm99.top/ups/ s4zad8wkdu8k"
- `ISC_014358` [English, prob_scam=0.001] "DEAR Customer your /// JIOSIM KYC have be suspend your"
- `ISC_016161` [English, prob_scam=0.001] "be Blocked Today Update your Pancard Thank You S B I. pls update by http://jujriupadetechus.in BillBALANCEISS LTD"
- `ISC_022989` [English, prob_scam=0.001] "| am Pat. | tried to call and left a voicemail concerning biz financing. Give me a ring back to discuss details."
- `ISC_008954` [English, prob_scam=0.001] "Teamvier. Id: 531 812 529. Password: 8vx52q       "
- `ISC_008677` [English, prob_scam=0.001] "The video is now on Youtube and Facebook. Www.bit.ly/marriageandmathematics and I sent the phone version to ife (4mb)       "

## Qualitative observations

Reading the actual examples above (not just the counts) surfaces two
distinct, concrete patterns.

**A cluster of clearly benign "forward"-style messages appears to be
gold-labeled scam.** Among the highest-confidence false negatives,
`ISC_007143` ("A small dot can stop a big sentence..."), `ISC_007178`
("The ups and downs in life are what make us who we are..."), `ISC_007123`
("What is status? Its spending the money which we dont have..."), and
`ISC_007191` ("Start by doing whats necessary...") are all generic
inspirational/motivational quote-forward texts with no scam content
whatsoever, yet are labeled `label=1` (scam) in the dataset. Also in this
group: `ISC_001385` ("For sale - arsenal dartboard...", a classified ad),
`ISC_005320` (a religious blessing/prayer-forward message), and
`ISC_006907` (a public-health Ebola-awareness message) — none of these read
as scam attempts. The four quote-messages' consecutive `ISC_0071xx` IDs
suggest they may come from the same batch/source tag rather than being
independent labeling mistakes. `ISC_007123` shows up again, with the same
`prob_scam≈0.000`, in `reports/error_analysis_indicbertv2.md`'s false
negatives — the same model-confident disagreement from a second,
independently fine-tuned model, which is more evidence this is a label
issue rather than noise specific to one model.

**A smaller set of false positives look like genuine phishing templates
mislabeled benign**, consistent with what `reports/error_analysis_xlmr.md`
already flagged for XLM-RoBERTa: `ISC_019641` ("Your delivery have be
return to your local PostOffice branch due to an unpaid parcel fee...") is
a textbook parcel-delivery-fee phishing template, and `ISC_050063` ("NAB
ALERT Your NAB acces S will be lock if you do not Authorise your
device...") reads as a bank-account-lock phishing message, yet both are
labeled benign. `ISC_019641` also appears in
`reports/error_analysis_indicbertv2.md`'s false positives with the same
pattern — again, a second model independently flagging the same record.

The remaining false positives (e.g. `ISC_005925` an Airtel data-bonus
promo, `ISC_009753`/`ISC_008880`/`ISC_008187` free-SMS/chat-site
invitations, `ISC_052114` a DND-activation confirmation) and the remaining
false negatives (e.g. `ISC_012985`, `ISC_014358`, `ISC_016161` — garbled
but recognizable parcel/KYC/PAN-card phishing templates the model likely
missed due to the heavy spelling corruption) look like more ordinary model
behavior: reasonable promotional-vs-scam boundary confusion, or genuine
misses on badly garbled text.

**This is not a label change being made here** — per project policy, labels
are never silently altered, and this file only reports what the *existing*
canonical labels and model predictions say. The cross-model-consistent
examples above (same record, same disagreement, independently flagged by
two separately fine-tuned models) are a stronger candidate for a future
manual label-quality spot-check than a single model's errors would be on
their own — still not acted on in this pass.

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
