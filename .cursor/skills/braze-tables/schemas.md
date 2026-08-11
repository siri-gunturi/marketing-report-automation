# Braze column schemas (`braze.datalake_sharing`)

Read this when you need exact columns. Prefer [table-index.md](table-index.md) first to pick a table.

**Types:** Snowflake types as shared. `TIME` is UNIX seconds unless noted. `[PII]` = treat as sensitive.

## Shared column groups

### Identity (most user-event tables)
- `ID` VARCHAR — globally unique event id
- `USER_ID` VARCHAR **[PII]** — Braze user id
- `EXTERNAL_USER_ID` VARCHAR **[PII]** — external id (nullable)
- `DEVICE_ID` VARCHAR — device id (when present)
- `APP_GROUP_ID` VARCHAR — app group BSON id
- `APP_GROUP_API_ID` VARCHAR — app group API id
- `APP_API_ID` VARCHAR — app API id (when present)
- `TIME` NUMBER(38,0) — event UNIX seconds
- `SF_CREATED_AT` TIMESTAMP_NTZ/LTZ — Snowpipe ingest time

### Demographics (subset of tables)
- `GENDER`, `COUNTRY`, `LANGUAGE` VARCHAR **[PII]**
- `TIMEZONE` VARCHAR

### Device context
- `SDK_VERSION`, `PLATFORM`, `OS_VERSION`, `DEVICE_MODEL` VARCHAR
- Often also: `RESOLUTION`, `CARRIER`, `BROWSER` VARCHAR
- Ads: `AD_ID` **[PII]**, `AD_ID_TYPE` (`ios_idfa`|`google_ad_id`|`windows_ad_id`|`roku_ad_id`), `AD_TRACKING_ENABLED` BOOLEAN

### Campaign attribution
- `CAMPAIGN_ID`, `CAMPAIGN_API_ID`, `CAMPAIGN_NAME`
- `MESSAGE_VARIATION_API_ID`, `MESSAGE_VARIATION_NAME`
- `DISPATCH_ID`, `SEND_ID`

### Canvas attribution
- `CANVAS_ID`, `CANVAS_API_ID`, `CANVAS_NAME`
- `CANVAS_VARIATION_API_ID`, `CANVAS_VARIATION_NAME`
- `CANVAS_STEP_API_ID`, `CANVAS_STEP_NAME`
- `CANVAS_STEP_MESSAGE_VARIATION_API_ID`

### Abort / retry
- Abort: `ABORT_TYPE` (`liquid_abort_message`|`quiet_hours`|`rate_limit`), `ABORT_LOG` **[PII]**
- Retry: `RETRY_TYPE`, `RETRY_LOG`

---

## Agent Console

### AGENTCONSOLE_AGENTEXECUTED_SHARED
Kafka record when an Agent Console agent is executed.

| Column | Type | Notes |
|--------|------|-------|
| ID | VARCHAR | Globally unique event id |
| INVOCATION_ID | VARCHAR | Globally unique message id |
| REQUEST_ID | VARCHAR | Overall LLM request / execution id |
| DURATION | NUMBER(38,0) | Session duration (seconds) |
| PROMPT_TOKENS | NUMBER(38,0) | |
| COMPLETION_TOKENS | NUMBER(38,0) | |
| TOTAL_TOKENS | NUMBER(38,0) | |
| CACHE_TOKENS | NUMBER(38,0) | |
| REASONING_TOKENS | NUMBER(38,0) | |
| TIME | NUMBER(38,0) | UNIX seconds |
| APP_GROUP_ID | VARCHAR | |
| AGENT_ID | VARCHAR | CustomerDefinedAgent BSON id |
| AGENT_NAME | VARCHAR | |
| MODEL_PROVIDER | VARCHAR | |
| MODEL_NAME | VARCHAR | |
| PROVIDER_REQUEST_ID | VARCHAR | Provider API request id |
| CACHE_HIT | BOOLEAN | |
| LLM_OWNED_BY_CUSTOMER | BOOLEAN | true = customer API key; false = Braze |
| IS_ERROR | BOOLEAN | |
| CANVAS_NAME | VARCHAR | |
| CANVAS_VARIATION_NAME | VARCHAR | |
| CANVAS_STEP_NAME | VARCHAR | |
| CANVAS_API_ID | VARCHAR | |
| CANVAS_VARIATION_API_ID | VARCHAR | |
| CANVAS_STEP_API_ID | VARCHAR | |
| USER_ID | VARCHAR | **[PII]** |
| EXTERNAL_USER_ID | VARCHAR | **[PII]** |
| INPUT | VARCHAR | **[PII]** LLM input |
| OUTPUT | VARCHAR | **[PII]** LLM response |
| INVOCATION_SOURCE | VARCHAR | Ruby object that invoked the request |
| ERROR | VARCHAR | Error name |
| SF_CREATED_AT | TIMESTAMP_NTZ(9) | |

### AGENTCONSOLE_TOOLINVOCATION_SHARED
When a tool is executed. Join to executions on `REQUEST_ID`.

| Column | Type | Notes |
|--------|------|-------|
| ID | VARCHAR | |
| TOOL_CALL_ID | VARCHAR | |
| DURATION | NUMBER(38,0) | seconds |
| TIME | NUMBER(38,0) | |
| APP_GROUP_ID | VARCHAR | |
| AGENT_ID | VARCHAR | |
| AGENT_NAME | VARCHAR | |
| IS_ERROR | BOOLEAN | |
| TOOL_NAME | VARCHAR | |
| TOOL_ARGUMENTS | VARCHAR | JSON args |
| INVOCATION_SOURCE | VARCHAR | |
| REQUEST_ID | VARCHAR | Join key to AGENTEXECUTED |
| SF_CREATED_AT | TIMESTAMP_NTZ(9) | |

---

## Changelogs & snapshots

### CHANGELOGS_GLOBALCONTROLGROUP_SHARED
| Column | Type | Notes |
|--------|------|-------|
| ID | VARCHAR | |
| APP_GROUP_ID | VARCHAR | |
| APP_GROUP_API_ID | VARCHAR | |
| TIME | NUMBER(38,0) | |
| RANDOM_BUCKET_NUMBER | NUMBER(38,0) | New bucket |
| GLOBAL_CONTROL_GROUP | BOOLEAN | Bucket now in GCG |
| PREVIOUS_GLOBAL_CONTROL_GROUP | BOOLEAN | Was in GCG before |
| SF_CREATED_AT | TIMESTAMP_NTZ(9) | |

### CHANGELOGS_CAMPAIGN_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `API_ID`, `NAME`, `CONVERSION_BEHAVIORS` ARRAY, `ACTIONS` ARRAY

### CHANGELOGS_CANVAS_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `API_ID`, `NAME`, `CONVERSION_BEHAVIORS` ARRAY, `VARIATIONS` ARRAY

### SNAPSHOTS_APP_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `API_ID`, `NAME`

### SNAPSHOTS_CANVAS_FLOW_STEP_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `TYPE`, `API_STEP_ID`, `EXPERIMENT_SPLITS` ARRAY, `CONVERSION_BEHAVIORS` ARRAY, `NAME`

### SNAPSHOTS_CANVAS_STEP_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `API_ID`, `NAME`, `ACTIONS` ARRAY

### SNAPSHOTS_CANVAS_VARIATION_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `API_ID`, `NAME`

### SNAPSHOTS_CAMPAIGN_MESSAGE_VARIATION_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `API_ID`, `NAME`

### SNAPSHOTS_EXPERIMENT_STEP_SHARED
`ID`, `TIME`, `APP_GROUP_ID`, `TYPE`, `API_STEP_ID`, `EXPERIMENT_SPLITS` ARRAY, `CONVERSION_BEHAVIORS` ARRAY, `NAME`

---

## User behaviors

### USERS_BEHAVIORS_APP_FIRSTSESSION_SHARED
Identity + `SESSION_ID`, demographics, device context, `SF_CREATED_AT` TIMESTAMP_LTZ(9)

### USERS_BEHAVIORS_APP_SESSIONSTART_SHARED
Identity + `SESSION_ID`, device context (no demographics on this table)

### USERS_BEHAVIORS_APP_SESSIONEND_SHARED
Identity + `SESSION_ID`, `DURATION` FLOAT (seconds), device context

### USERS_BEHAVIORS_APP_NEWSFEEDIMPRESSION_SHARED
Identity + device context

### USERS_BEHAVIORS_CUSTOMEVENT_SHARED
Identity + demographics + device + ads +:
- `NAME` VARCHAR — custom event name
- `PROPERTIES` VARCHAR — JSON-encoded properties
- `SF_CREATED_AT` TIMESTAMP_LTZ(9)

### USERS_BEHAVIORS_PURCHASE_SHARED
Identity + device + ads +:
- `PRODUCT_ID` VARCHAR
- `PRICE` FLOAT
- `CURRENCY` VARCHAR
- `PROPERTIES` VARCHAR — JSON string

### USERS_BEHAVIORS_INSTALLATTRIBUTION_SHARED
Identity + `SOURCE` VARCHAR (partner/source)

### USERS_BEHAVIORS_UNINSTALL_SHARED
Identity (+ `APP_API_ID`)

### USERS_BEHAVIORS_UPGRADEDAPP_SHARED
Identity + device + `OLD_APP_VERSION`, `NEW_APP_VERSION`

### USERS_BEHAVIORS_LOCATION_SHARED
Identity + device + ads +:
- `LATITUDE`, `LONGITUDE`, `ALTITUDE` FLOAT **[PII]**
- `LL_ACCURACY`, `ALT_ACCURACY` FLOAT

### USERS_BEHAVIORS_GEOFENCE_DATAEVENT_SHARED / USERS_BEHAVIORS_GEOFENCE_RECORDEVENT_SHARED
Identity + device +:
- `EVENT_TYPE` VARCHAR — e.g. `enter` / `exit`
- `LOCATION_SET_ID`, `GEOFENCE_ID` VARCHAR
Note: DataEvent = batched/complete; RecordEvent = realtime, may miss rate-limited events.

### USERS_BEHAVIORS_LIVEACTIVITY_PUSHTOSTARTTOKENCHANGE_SHARED
Identity + `ACTIVITY_ATTRIBUTES_TYPE`, `PUSH_TO_START_TOKEN`, `IOS_PUSH_TOKEN_APNS_GATEWAY` (1=dev, 2=prod), `PUSH_TOKEN_STATE_CHANGE_TYPE`

### USERS_BEHAVIORS_LIVEACTIVITY_UPDATETOKENCHANGE_SHARED
Identity + `ACTIVITY_ID`, `UPDATE_TOKEN`, APNS gateway, `PUSH_TOKEN_STATE_CHANGE_TYPE`

### USERS_BEHAVIORS_PUSHNOTIFICATION_TOKENSTATECHANGE_SHARED
| Column | Notes |
|--------|-------|
| TIME, TIME_MS | seconds + ms |
| PLATFORM, APP_API_ID | |
| PUSH_TOKEN | |
| PUSH_TOKEN_DEVICE_ID | |
| PUSH_TOKEN_CREATED_AT, PUSH_TOKEN_UPDATED_AT | UNIX |
| WEB_PUSH_TOKEN_USER_AUTH, WEB_PUSH_TOKEN_PUBLIC_KEY, WEB_PUSH_TOKEN_VAPID_PUBLIC_KEY | web only |
| IOS_PUSH_TOKEN_APNS_GATEWAY | 1=dev, 2=prod |
| PUSH_TOKEN_STATE_CHANGE_TYPE | |
| PUSH_TOKEN_PROVISIONALLY_OPTED_IN | BOOLEAN |
| PUSH_TOKEN_FOREGROUND_PUSH_DISABLED | BOOLEAN |

### USERS_BEHAVIORS_SUBSCRIPTION_GLOBALSTATECHANGE_SHARED
Identity +:
- `EMAIL_ADDRESS` **[PII]**, `CHANNEL_IDENTIFIER` **[PII]**
- `CHANNEL`, `SUBSCRIPTION_STATUS` (`Subscribed`|`Unsubscribed`|`Opted In`)
- `STATE_CHANGE_SOURCE` — REST API, SDK, Dashboard, etc.
- Optional campaign/Canvas attribution + names
- `SEND_ID`

### USERS_BEHAVIORS_SUBSCRIPTIONGROUP_STATECHANGE_SHARED
Like global, plus:
- `PHONE_NUMBER` **[PII]** e.164
- `SUBSCRIPTION_GROUP_API_ID`
- `DISPATCH_ID`
- campaign/Canvas attribution fields

---

## Campaigns

### USERS_CAMPAIGNS_CONVERSION_SHARED
Identity + campaign attribution + demographics +:
- `CONVERSION_BEHAVIOR_INDEX` NUMBER
- `CONVERSION_BEHAVIOR` VARCHAR — JSON describing behavior

### USERS_CAMPAIGNS_ENROLLINCONTROL_SHARED
Identity + campaign attribution + demographics

### USERS_CAMPAIGNS_FREQUENCYCAP_SHARED
Identity + campaign attribution + `CHANNEL` + demographics

### USERS_CAMPAIGNS_REVENUE_SHARED
Identity + campaign attribution + demographics +:
- `REVENUE` NUMBER(38,0) — USD cents in primary conversion period

---

## Canvas

### USERS_CANVAS_ENTRY_SHARED
Identity + Canvas attribution + demographics + `IN_CONTROL_GROUP` BOOLEAN

### USERS_CANVAS_EXIT_MATCHEDAUDIENCE_SHARED / USERS_CANVAS_EXIT_PERFORMEDEVENT_SHARED
Identity + Canvas attribution (+ step/variation names)

### USERS_CANVAS_CONVERSION_SHARED
Identity + Canvas attribution + demographics + `CONVERSION_BEHAVIOR_INDEX`, `CONVERSION_BEHAVIOR` JSON string

### USERS_CANVAS_REVENUE_SHARED
Identity + Canvas attribution + demographics + `REVENUE` (USD cents)

### USERS_CANVAS_FREQUENCYCAP_SHARED
Identity + Canvas attribution + `CHANNEL` + demographics

### USERS_CANVAS_COSTEP_SEND_SHARED
Identity + `DISPATCH_ID`, `CHANNEL`, Canvas ids +:
- `CONTENT_OPTIMIZER_STEP_ID`, `COMBINATION_TOKEN`

### USERS_CANVAS_EXPERIMENTSTEP_SPLITENTRY_SHARED
Canvas + `EXPERIMENT_STEP_API_ID`, `EXPERIMENT_SPLIT_API_ID`, `EXPERIMENT_SPLIT_NAME`, `IN_CONTROL_GROUP`

### USERS_CANVAS_EXPERIMENTSTEP_CONVERSION_SHARED
Experiment split fields + `CONVERSION_BEHAVIOR_INDEX`, `CONVERSION_BEHAVIOR`

### USERS_CANVASSTEP_PROGRESSION_SHARED
Canvas attribution +:
- `PROGRESSION_TYPE` VARCHAR
- `IS_CANVAS_ENTRY` BOOLEAN
- `EXIT_REASON` VARCHAR
- `CANVAS_ENTRY_ID` VARCHAR — instance of user in canvas
- `NEXT_STEP_ID`, `NEXT_STEP_API_ID`

---

## Messages — common patterns by channel

Unless noted, message event tables include **identity**, **campaign and/or Canvas attribution**, and often **demographics**. Channel-specific extras below.

### Banner (`USERS_MESSAGES_BANNER_*`)
Tables: `ABORT`, `IMPRESSION`, `CLICK`, `DISMISS`
Extras: device/browser context, ads, `BANNER_PLACEMENT_ID`; click/dismiss may include `BUTTON_ID`; abort has abort fields.

### Content Card (`USERS_MESSAGES_CONTENTCARD_*`)
Tables: `ABORT`, `SEND`, `IMPRESSION`, `CLICK`, `DISMISS`
Extras: `CONTENT_CARD_ID` (not on abort); send has `MESSAGE_EXTRAS` **[PII]** JSON; engagement has device/ads.

### Email (`USERS_MESSAGES_EMAIL_*`)
| Table | Key extras |
|-------|------------|
| ABORT | `EMAIL_ADDRESS` **[PII]**, `IP_POOL`, abort fields |
| SEND | `EMAIL_ADDRESS`, `IP_POOL`, `MESSAGE_EXTRAS` **[PII]**, `ESP`, `FROM_DOMAIN` |
| DELIVERY | email + `SENDING_IP`, `IP_POOL`, `ESP`, `FROM_DOMAIN` |
| OPEN | email + `USER_AGENT`, `IP_POOL`, `MACHINE_OPEN`, `ESP`, `FROM_DOMAIN`, `IS_AMP` |
| CLICK | email + `URL`, `USER_AGENT`, `LINK_ID`, `LINK_ALIAS`, `ESP`, `FROM_DOMAIN`, `IS_AMP`, `IS_SUSPECTED_BOT_CLICK`, `SUSPECTED_BOT_CLICK_REASON` ARRAY |
| BOUNCE | email + `SENDING_IP`, `IP_POOL`, `BOUNCE_REASON` **[PII]**, `ESP`, `FROM_DOMAIN`, `IS_DROP` |
| SOFTBOUNCE | like bounce without `IS_DROP` |
| DEFERRAL | `RECIPIENT_DOMAIN`, `DEFERRAL_REASON` **[PII]**, `ATTEMPT_COUNT`, ESP/IP fields |
| MARKASSPAM | email + `USER_AGENT`, `IP_POOL`, ESP/domain |
| UNSUBSCRIBE | email + `IP_POOL` |
| RETRY | retry fields + email + `IP_POOL` |

### Feature flag
`USERS_MESSAGES_FEATUREFLAG_IMPRESSION_SHARED`: `FEATURE_FLAG_ID_NAME` + campaign/Canvas attribution + device/demographics

### In-app message (`USERS_MESSAGES_INAPPMESSAGE_*`)
Tables: `ABORT`, `IMPRESSION`, `CLICK`
Extras: `CARD_API_ID`, `VERSION` (legacy/triggered), device/ads; click has `BUTTON_ID`; impression has `MESSAGE_EXTRAS`, `LOCALE_KEY` **[PII]**

### News feed card (`USERS_MESSAGES_NEWSFEEDCARD_*`)
Tables: `ABORT`, `IMPRESSION`, `CLICK`
Extras: `CARD_API_ID` + device/demographics (no campaign names on these tables)

### LINE (`USERS_MESSAGES_LINE_*`)
Extras: `NATIVE_LINE_ID` **[PII]**, `LINE_CHANNEL_ID`, `LINE_CHANNEL_NAME`, `SUBSCRIPTION_GROUP_API_ID`
- SEND: `MESSAGE_EXTRAS`
- CLICK: `URL`, `SHORT_URL`, `USER_AGENT`, `IS_SUSPECTED_BOT_CLICK`
- INBOUNDRECEIVE: `MESSAGE_BODY`, `MEDIA_ID`
- ABORT/RETRY: abort/retry fields

### Live Activity messages
- SEND / OUTCOME: `ACTIVITY_ID`, `ACTIVITY_ATTRIBUTES_TYPE`, tokens, `LIVE_ACTIVITY_EVENT_TYPE` (`start`|`update`|`end`); OUTCOME adds `LIVE_ACTIVITY_EVENT_OUTCOME`

### Push (`USERS_MESSAGES_PUSHNOTIFICATION_*`)
| Table | Key extras |
|-------|------------|
| SEND | `PUSH_TOKEN`, `PLATFORM`, ads, `MESSAGE_EXTRAS`, `IS_SAMPLED`, `LOCALE_KEY` |
| BOUNCE | `PUSH_TOKEN`, `PLATFORM`, ads |
| OPEN | device + `BUTTON_STRING`, `BUTTON_ACTION_TYPE` (`uri`|`deep_link`|`none`|`close`), `SLIDE_ID`, `SLIDE_ACTION_TYPE`, ads |
| INFLUENCEDOPEN | device context |
| IOSFOREGROUND | device + ads |
| ABORT / RETRY | platform + abort/retry fields |

### RCS (`USERS_MESSAGES_RCS_*`)
Phone/sender fields **[PII]** where noted: `TO_PHONE_NUMBER`, `USER_PHONE_NUMBER`, `FROM_RCS_SENDER`, `TO_RCS_SENDER`
- SEND: `CATEGORY` (opt-in/out/help/custom), `MESSAGE_EXTRAS`, `SUBSCRIPTION_GROUP_API_ID`
- DELIVERY / READ / REJECTION / CLICK / INBOUND / ABORT as named
- CLICK: `INTERACTION_TYPE`, `ELEMENT_LABEL`, `ELEMENT_TYPE`, bot flags, `URL`/`SHORT_URL`
- REJECTION: `ERROR`, `PROVIDER_ERROR_CODE`, `IS_SMS_FALLBACK`
- INBOUND: `ACTION`, `MESSAGE_BODY`, `MEDIA_URLS` ARRAY

### SMS (`USERS_MESSAGES_SMS_*`)
- Phone: `TO_PHONE_NUMBER` **[PII]**, `FROM_PHONE_NUMBER`, `USER_PHONE_NUMBER` **[PII]**, `INBOUND_PHONE_NUMBER`
- `SUBSCRIPTION_GROUP_API_ID` (inbound also has `SUBSCRIPTION_GROUP_ID`)
- SEND: `CATEGORY`, `MESSAGE_EXTRAS`
- CARRIERSEND / DELIVERY / REJECTION: from/to phone as applicable
- DELIVERY/DELIVERYFAILURE/REJECTION: `IS_SMS_FALLBACK` on some
- DELIVERYFAILURE/REJECTION: `ERROR`, `PROVIDER_ERROR_CODE`
- INBOUND: `ACTION`, `MESSAGE_BODY`, `MEDIA_URLS`
- SHORTLINKCLICK: `URL`, `SHORT_URL`, `USER_AGENT`, bot flags

### Webhook (`USERS_MESSAGES_WEBHOOK_*`)
- SEND: `MESSAGE_EXTRAS` **[PII]**
- FAILURE: `HTTP_STATUS_CODE`, `ENDPOINT_URL`, `HOST`, `URL_PATH`, `RAW_RESPONSE`, `CONTENT_LENGTH`, `RETRY_COUNT`, `WEBHOOK_DURATION` (ms), `WEBHOOK_FAILURE_SOURCE`, `IS_TERMINAL`
- ABORT / RETRY: standard abort/retry

### WhatsApp (`USERS_MESSAGES_WHATSAPP_*`)
Common: `TO_PHONE_NUMBER` **[PII]**, `FROM_PHONE_NUMBER`, `SUBSCRIPTION_GROUP_API_ID`, `BSUID`, often `TEMPLATE_NAME` **[PII]**, `MESSAGE_ID`, `FLOW_ID`
- SEND: `MESSAGE_EXTRAS`
- FAILURE: `PROVIDER_ERROR_CODE`, `PROVIDER_ERROR_TITLE`
- CLICK: `URL`, `SHORT_URL`, `USER_AGENT`, `USER_PHONE_NUMBER`
- INBOUND: `ACTION`, `MESSAGE_BODY`, `MEDIA_URLS`, `QUICK_REPLY_TEXT`, `CATALOG_ID`, `PRODUCT_ID`, `FLOW_RESPONSE_JSON` **[PII]**, `IN_REPLY_TO`, `INBOUND_PHONE_NUMBER`

---

## Profile & user lifecycle

### USERS_PROFILE_UPDATE_SHARED
Update stream (not full current profile).

| Column | Notes |
|--------|-------|
| TIME, TIME_MS | |
| UPDATE_SOURCE | |
| ARCHIVED | BOOLEAN — user archived |
| FIRST_NAME, LAST_NAME, EMAIL_ADDRESS, GENDER, PHONE_NUMBER, DOB, HOME_CITY, COUNTRY, LANGUAGE | **[PII]** |
| TIMEZONE | |
| CUSTOM_ATTRIBUTES | VARCHAR — JSON of **updated** custom attributes |
| APP_API_ID | optional |

### USERS_RANDOMBUCKETNUMBERUPDATE_SHARED
`RANDOM_BUCKET_NUMBER`, `PREV_RANDOM_BUCKET_NUMBER` + identity

### USERS_USERDELETEREQUEST_SHARED
`USER_ID`, `APP_GROUP_ID`, `APP_GROUP_API_ID`, `TIME` (no external id)

### USERS_USERORPHAN_SHARED
Identity + `ORPHANED_BY_ID` — BSON id of surviving merged profile
