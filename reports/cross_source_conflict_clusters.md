# Cross-Source Conflict Clusters

Conflicts grouped by message template (digits and URLs replaced with placeholders), largest first. Only clusters with 5 or more members are listed individually here; everything (including singletons) is in `data/interim/cross_source_conflict_clusters.csv`.

- Total conflict groups: 7341
- Total distinct templates: 7251
- Conflicts covered by clusters of 5+: 31 (0.4%)
- Conflicts covered by clusters of 2+: 146 (2.0%)

## Disagreement direction (all conflicts)

- smishing=benign, scamshield=scam: 6526
- smishing=scam, scamshield=benign: 814
- other (multi-value within a source): 1

## Clusters with 5+ members

### Cluster size 8

Example message: `The USPS package has arrived at the warehouse and cannot be delivered due to incomplete address information. Please confirm your address in the link within 12 hours. https://uspgfs.top (Please reply to Y, then exit the SMS, open the SMS activation link again, or copy the link to Safari browser and open it) The US Postal team wishes you a wonderful day`

Direction breakdown: smishing=scam, scamshield=benign: 8

Conflict IDs: CSX_001107|CSX_001142|CSX_001145|CSX_001281|CSX_001288|CSX_001297|CSX_001303|CSX_001304

### Cluster size 7

Example message: `The USPS package arrived at the warehouse but could not be delivered due to incomplete address information. Please confirm your address in the link. https://uspsikqc.top (Please reply Y, then exit the text message and open it again to activate the link, or copy the link and open it in your Safari browser). The USPS team wishes you a wonderful day!`

Direction breakdown: smishing=scam, scamshield=benign: 7

Conflict IDs: CSX_001019|CSX_001040|CSX_001080|CSX_001188|CSX_001202|CSX_001250|CSX_001255

### Cluster size 6

Example message: `Your Amazon Account has been locked. We recently received multiple failed login attempts to your account. Recovery your account immediately click link bellow: http://s953782679.onlinehome.us/custapp Please take action on your account within 48 hours to avoid permanent suspension. Regards, Amazon Service `

Direction breakdown: smishing=scam, scamshield=benign: 6

Conflict IDs: CSX_000723|CSX_000741|CSX_000742|CSX_000821|CSX_000901|CSX_000928

### Cluster size 5

Example message: `We regret to inform you that your Netflix membership has been placed on hold due to issues with your billing information. We kindly request to update your billing information as soon as possible to continue using your account without any interruption. To update your billing information, please follow the instructions by click on link below : https://pagesntflix.ffm.to/pb6d2yo Netflix Services`

Direction breakdown: smishing=scam, scamshield=benign: 5

Conflict IDs: CSX_000810|CSX_000823|CSX_000825|CSX_000929|CSX_000930

### Cluster size 5

Example message: `The USPS package has arrived at the warehouse and cannot be delivered due to incomplete address information. Please confirm your address in the link. https://uspspgcm.com (Please reply to 1, then exit the SMS, open the SMS activation link again, or copy the link to Safari browser and open it) The US Postal team wishes you a wonderful day!`

Direction breakdown: smishing=scam, scamshield=benign: 5

Conflict IDs: CSX_001127|CSX_001139|CSX_001140|CSX_001180|CSX_001220
