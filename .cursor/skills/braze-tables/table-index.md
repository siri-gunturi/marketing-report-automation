# Braze table index (`braze.datalake_sharing`)

One row ≈ one Currents/Kafka event (except changelog/snapshot metadata tables).

## Agent Console

| Table | Description |
|-------|-------------|
| `AGENTCONSOLE_AGENTEXECUTED_SHARED` | Agent Console LLM execution (tokens, model, Canvas context, I/O) |
| `AGENTCONSOLE_TOOLINVOCATION_SHARED` | Tool call within an agent execution |

## Changelogs & snapshots (metadata)

| Table | Description |
|-------|-------------|
| `CHANGELOGS_CAMPAIGN_SHARED` | Campaign definition changes |
| `CHANGELOGS_CANVAS_SHARED` | Canvas definition changes |
| `CHANGELOGS_GLOBALCONTROLGROUP_SHARED` | Global control group bucket changes |
| `SNAPSHOTS_APP_SHARED` | App snapshots |
| `SNAPSHOTS_CAMPAIGN_MESSAGE_VARIATION_SHARED` | Campaign message variation snapshots |
| `SNAPSHOTS_CANVAS_FLOW_STEP_SHARED` | Canvas flow step snapshots |
| `SNAPSHOTS_CANVAS_STEP_SHARED` | Canvas step snapshots |
| `SNAPSHOTS_CANVAS_VARIATION_SHARED` | Canvas variation snapshots |
| `SNAPSHOTS_EXPERIMENT_STEP_SHARED` | Experiment step snapshots |

## User behaviors

| Table | Description |
|-------|-------------|
| `USERS_BEHAVIORS_APP_FIRSTSESSION_SHARED` | First session |
| `USERS_BEHAVIORS_APP_SESSIONSTART_SHARED` | Session start |
| `USERS_BEHAVIORS_APP_SESSIONEND_SHARED` | Session end (+ duration) |
| `USERS_BEHAVIORS_APP_NEWSFEEDIMPRESSION_SHARED` | News feed view |
| `USERS_BEHAVIORS_CUSTOMEVENT_SHARED` | Custom event (`NAME`, `PROPERTIES` JSON) |
| `USERS_BEHAVIORS_PURCHASE_SHARED` | Purchase |
| `USERS_BEHAVIORS_INSTALLATTRIBUTION_SHARED` | Install attribution |
| `USERS_BEHAVIORS_UNINSTALL_SHARED` | Uninstall |
| `USERS_BEHAVIORS_UPGRADEDAPP_SHARED` | App upgrade |
| `USERS_BEHAVIORS_LOCATION_SHARED` | Recorded location |
| `USERS_BEHAVIORS_GEOFENCE_DATAEVENT_SHARED` | Geofence (batched / complete) |
| `USERS_BEHAVIORS_GEOFENCE_RECORDEVENT_SHARED` | Geofence (realtime / may miss) |
| `USERS_BEHAVIORS_LIVEACTIVITY_PUSHTOSTARTTOKENCHANGE_SHARED` | Live Activity push-to-start token change |
| `USERS_BEHAVIORS_LIVEACTIVITY_UPDATETOKENCHANGE_SHARED` | Live Activity update token change |
| `USERS_BEHAVIORS_PUSHNOTIFICATION_TOKENSTATECHANGE_SHARED` | Push token state change |
| `USERS_BEHAVIORS_SUBSCRIPTION_GLOBALSTATECHANGE_SHARED` | Global channel subscription change |
| `USERS_BEHAVIORS_SUBSCRIPTIONGROUP_STATECHANGE_SHARED` | Subscription group state change |

## Campaigns

| Table | Description |
|-------|-------------|
| `USERS_CAMPAIGNS_CONVERSION_SHARED` | Campaign conversion |
| `USERS_CAMPAIGNS_ENROLLINCONTROL_SHARED` | Enrolled in campaign control |
| `USERS_CAMPAIGNS_FREQUENCYCAP_SHARED` | Frequency capped for campaign |
| `USERS_CAMPAIGNS_REVENUE_SHARED` | Revenue in primary conversion window (USD cents) |

## Canvas

| Table | Description |
|-------|-------------|
| `USERS_CANVAS_ENTRY_SHARED` | Canvas entry |
| `USERS_CANVAS_EXIT_MATCHEDAUDIENCE_SHARED` | Exit via audience match |
| `USERS_CANVAS_EXIT_PERFORMEDEVENT_SHARED` | Exit via performed event |
| `USERS_CANVAS_CONVERSION_SHARED` | Canvas conversion |
| `USERS_CANVAS_REVENUE_SHARED` | Canvas revenue (USD cents) |
| `USERS_CANVAS_FREQUENCYCAP_SHARED` | Frequency capped in Canvas |
| `USERS_CANVAS_COSTEP_SEND_SHARED` | Content optimization step send |
| `USERS_CANVAS_EXPERIMENTSTEP_SPLITENTRY_SHARED` | Experiment split entry |
| `USERS_CANVAS_EXPERIMENTSTEP_CONVERSION_SHARED` | Experiment step conversion |
| `USERS_CANVASSTEP_PROGRESSION_SHARED` | Step progression / exit reasons |

## Messages — Banner

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_BANNER_ABORT_SHARED` | Banner aborted |
| `USERS_MESSAGES_BANNER_IMPRESSION_SHARED` | Banner viewed |
| `USERS_MESSAGES_BANNER_CLICK_SHARED` | Banner clicked |
| `USERS_MESSAGES_BANNER_DISMISS_SHARED` | Banner dismissed |

## Messages — Content Card

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_CONTENTCARD_ABORT_SHARED` | Content card aborted |
| `USERS_MESSAGES_CONTENTCARD_SEND_SHARED` | Content card sent |
| `USERS_MESSAGES_CONTENTCARD_IMPRESSION_SHARED` | Content card viewed |
| `USERS_MESSAGES_CONTENTCARD_CLICK_SHARED` | Content card clicked |
| `USERS_MESSAGES_CONTENTCARD_DISMISS_SHARED` | Content card dismissed |

## Messages — Email

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_EMAIL_ABORT_SHARED` | Email aborted pre-send |
| `USERS_MESSAGES_EMAIL_SEND_SHARED` | Email sent |
| `USERS_MESSAGES_EMAIL_DELIVERY_SHARED` | Email delivered |
| `USERS_MESSAGES_EMAIL_OPEN_SHARED` | Email opened (`MACHINE_OPEN`) |
| `USERS_MESSAGES_EMAIL_CLICK_SHARED` | Email link clicked |
| `USERS_MESSAGES_EMAIL_BOUNCE_SHARED` | Hard bounce |
| `USERS_MESSAGES_EMAIL_SOFTBOUNCE_SHARED` | Soft bounce |
| `USERS_MESSAGES_EMAIL_DEFERRAL_SHARED` | Deferred |
| `USERS_MESSAGES_EMAIL_MARKASSPAM_SHARED` | Marked as spam |
| `USERS_MESSAGES_EMAIL_UNSUBSCRIBE_SHARED` | Unsubscribed via email |
| `USERS_MESSAGES_EMAIL_RETRY_SHARED` | Retry (message prioritization beta) |

## Messages — Feature Flag / In-App / News Feed

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_FEATUREFLAG_IMPRESSION_SHARED` | Feature flag viewed |
| `USERS_MESSAGES_INAPPMESSAGE_ABORT_SHARED` | IAM aborted |
| `USERS_MESSAGES_INAPPMESSAGE_IMPRESSION_SHARED` | IAM viewed |
| `USERS_MESSAGES_INAPPMESSAGE_CLICK_SHARED` | IAM clicked |
| `USERS_MESSAGES_NEWSFEEDCARD_ABORT_SHARED` | News feed card aborted |
| `USERS_MESSAGES_NEWSFEEDCARD_IMPRESSION_SHARED` | News feed card viewed |
| `USERS_MESSAGES_NEWSFEEDCARD_CLICK_SHARED` | News feed card clicked |

## Messages — LINE

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_LINE_ABORT_SHARED` | LINE aborted |
| `USERS_MESSAGES_LINE_SEND_SHARED` | LINE sent |
| `USERS_MESSAGES_LINE_CLICK_SHARED` | LINE click |
| `USERS_MESSAGES_LINE_INBOUNDRECEIVE_SHARED` | Inbound LINE |
| `USERS_MESSAGES_LINE_RETRY_SHARED` | LINE retry |

## Messages — Live Activity

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_LIVEACTIVITY_SEND_SHARED` | Live Activity send |
| `USERS_MESSAGES_LIVEACTIVITY_OUTCOME_SHARED` | Live Activity outcome |

## Messages — Push

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_PUSHNOTIFICATION_ABORT_SHARED` | Push aborted |
| `USERS_MESSAGES_PUSHNOTIFICATION_SEND_SHARED` | Push sent |
| `USERS_MESSAGES_PUSHNOTIFICATION_BOUNCE_SHARED` | Push bounce |
| `USERS_MESSAGES_PUSHNOTIFICATION_OPEN_SHARED` | Push open / button click |
| `USERS_MESSAGES_PUSHNOTIFICATION_INFLUENCEDOPEN_SHARED` | Influenced open |
| `USERS_MESSAGES_PUSHNOTIFICATION_IOSFOREGROUND_SHARED` | iOS foreground receive |
| `USERS_MESSAGES_PUSHNOTIFICATION_RETRY_SHARED` | Push retry |

## Messages — RCS

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_RCS_ABORT_SHARED` | RCS aborted |
| `USERS_MESSAGES_RCS_SEND_SHARED` | RCS sent |
| `USERS_MESSAGES_RCS_DELIVERY_SHARED` | RCS delivered |
| `USERS_MESSAGES_RCS_READ_SHARED` | RCS read |
| `USERS_MESSAGES_RCS_CLICK_SHARED` | RCS click / interaction |
| `USERS_MESSAGES_RCS_REJECTION_SHARED` | RCS rejected by carrier |
| `USERS_MESSAGES_RCS_INBOUNDRECEIVE_SHARED` | Inbound RCS |

## Messages — SMS

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_SMS_ABORT_SHARED` | SMS aborted |
| `USERS_MESSAGES_SMS_SEND_SHARED` | SMS sent |
| `USERS_MESSAGES_SMS_CARRIERSEND_SHARED` | SMS sent to carrier |
| `USERS_MESSAGES_SMS_DELIVERY_SHARED` | SMS delivered |
| `USERS_MESSAGES_SMS_DELIVERYFAILURE_SHARED` | SMS delivery failure to provider |
| `USERS_MESSAGES_SMS_REJECTION_SHARED` | SMS not delivered to user |
| `USERS_MESSAGES_SMS_INBOUNDRECEIVE_SHARED` | Inbound SMS |
| `USERS_MESSAGES_SMS_SHORTLINKCLICK_SHARED` | SMS short-link click |
| `USERS_MESSAGES_SMS_RETRY_SHARED` | SMS retry |

## Messages — Webhook

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_WEBHOOK_ABORT_SHARED` | Webhook aborted |
| `USERS_MESSAGES_WEBHOOK_SEND_SHARED` | Webhook sent |
| `USERS_MESSAGES_WEBHOOK_FAILURE_SHARED` | Webhook endpoint failure |
| `USERS_MESSAGES_WEBHOOK_RETRY_SHARED` | Webhook retry |

## Messages — WhatsApp

| Table | Description |
|-------|-------------|
| `USERS_MESSAGES_WHATSAPP_ABORT_SHARED` | WhatsApp aborted pre-Meta |
| `USERS_MESSAGES_WHATSAPP_SEND_SHARED` | WhatsApp sent to Meta |
| `USERS_MESSAGES_WHATSAPP_DELIVERY_SHARED` | WhatsApp delivered |
| `USERS_MESSAGES_WHATSAPP_READ_SHARED` | WhatsApp read |
| `USERS_MESSAGES_WHATSAPP_CLICK_SHARED` | WhatsApp click |
| `USERS_MESSAGES_WHATSAPP_FAILURE_SHARED` | WhatsApp failure after Meta |
| `USERS_MESSAGES_WHATSAPP_INBOUNDRECEIVE_SHARED` | Inbound WhatsApp |
| `USERS_MESSAGES_WHATSAPP_RETRY_SHARED` | WhatsApp retry |

## Profile & user lifecycle

| Table | Description |
|-------|-------------|
| `USERS_PROFILE_UPDATE_SHARED` | Profile update stream |
| `USERS_RANDOMBUCKETNUMBERUPDATE_SHARED` | Random bucket number change |
| `USERS_USERDELETEREQUEST_SHARED` | User delete request |
| `USERS_USERORPHAN_SHARED` | User orphaned via merge |
