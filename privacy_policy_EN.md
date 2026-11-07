---
title: Privacy Policy
document: privacy_policy
language: en
version: 0.0.1
status: draft
effective_date: null
last_reviewed: null
---

> **DRAFT: placeholder text, not legally binding.**

# Privacy Policy

> **DRAFT — not in force.** Prepared for legal review. Text in `[SQUARE BRACKETS]` is a placeholder to complete. Notes marked **Reviewer note** are for the legal reviewer and must be removed before publication.

| | |
|---|---|
| **Service** | Svalbard Watch ("SWI"), at [PRODUCTION URL] |
| **Controller** | Universitetssenteret på Svalbard AS (UNIS), org. no. 985 204 454, P.O. Box 156, 9171 Longyearbyen, Norway |
| **Contact** | [PRIVACY CONTACT EMAIL] |
| **Data Protection Officer** | [NAME / EMAIL OF UNIS PERSONVERNOMBUD] |

---

## 1. Summary

- Svalbard Watch has **no user accounts**. We do not ask for your name, email address or any other details about you.
- Your settings, drawn routes, pins and imported GPS tracks are **stored only in your browser**, on your device. They are not sent to us.
- Our servers keep **technical logs**, including IP addresses, to run and protect the Service.
- We use **privacy-friendly, cookie-free statistics** ([Umami / Plausible]) to count visits. These statistics do not identify you and are not used for advertising.
- Some map layers are loaded by your browser **directly from the original data provider**. Those providers receive your IP address (see section 5).
- We do not sell your data, use it for advertising, or build profiles of you.

## 2. Who is responsible

UNIS is the controller for the processing described in this policy. UNIS operates the Service through [the Arctic Safety Centre / DEPARTMENT].

The software behind the Service is open source, and volunteer contributors develop it. Contributors do **not** have access to the personal data processed by the Service, unless they also work for UNIS as operators of the Service and are bound by confidentiality.

## 3. Which data we process, why, and on what legal basis

The General Data Protection Regulation (GDPR) and the Norwegian Personal Data Act (personopplysningsloven) apply to Svalbard through the regulation FOR-2018-06-15-876.

### 3.1 Technical server logs

| | |
|---|---|
| **Data** | IP address, date and time, the requested address (URL, which can include map coordinates or a station ID), HTTP status, data volume, browser type (user agent), referring page |
| **Purpose** | Delivering the Service; keeping it secure and stable (detecting abuse, overload and attacks); troubleshooting |
| **Legal basis** | GDPR Art. 6(1)(f), legitimate interest in running a secure and functioning service |
| **Retention** | [N] days, then deleted [or anonymised] [**Reviewer note:** set and document a short retention period, e.g. 7–30 days, and confirm it is configured in the reverse proxy (Traefik) and in each backend service] |

### 3.2 Location requests (coordinates)

When you ask for information about a place, for example a point forecast, the nearest stations, or the elevation profile of a route you have drawn, your browser sends the **coordinates of that place or route** to our servers so they can calculate the answer. These coordinates describe the place you are looking at, which is **not necessarily where you are**. They are not linked to your identity. They are processed only to answer the request, and they may appear in the technical logs described in section 3.1.

The Service does **not** use your device's GPS or location services.

| | |
|---|---|
| **Legal basis** | GDPR Art. 6(1)(f), legitimate interest in providing the functions you ask for |
| **Retention** | Not stored beyond the technical logs (section 3.1) [and short-term technical caches] |

### 3.3 Usage statistics

We use [Umami / Plausible], an open-source analytics tool, hosted by UNIS on its own servers (section 4). It counts page views, the pages visited, the referring website, the browser and operating system type, the screen size category and the country (derived from the IP address).

- No cookies are set, and nothing is stored on or read from your device for statistics.
- The IP address is not stored. [Plausible: it is combined with the browser type and a salt that changes every day to give a short-lived, one-way identifier, so the same visitor is not counted twice within one day.] [Umami: it is hashed together with a rotating salt.] We cannot recognise you between days or across websites.
- The statistics are used only in aggregate, to understand how the Service is used and to improve it.

| | |
|---|---|
| **Legal basis** | GDPR Art. 6(1)(f), legitimate interest in measuring and improving the Service with as little intrusion as possible |
| **Retention** | Aggregated statistics are kept [for as long as the Service runs / N months] |
| **Opt-out** | [Describe, e.g. the tool respects the browser's "Do Not Track" setting / a toggle in Settings] |

[**Reviewer note:** confirm which tool is chosen and its exact configuration. If the chosen tool ends up storing or reading anything on the device (cookie, localStorage), ekomloven § 3-15 requires prior consent unless an exemption applies. Datatilsynet and Nkom guidance from 2025 should be checked.]

### 3.4 Data stored in your browser

To work, including in the field without a network connection, the Service stores the following **on your device** using the browser's `localStorage` and `IndexedDB`:

- your settings (language, theme, units, selected and ordered map layers, panel positions);
- which version of the Terms of Service you accepted and whether you finished the introduction tour;
- routes, areas and pins you draw, trip plans and GPS tracks you import (for example from a Garmin device);
- cached map and forecast data for offline use [**Reviewer note:** confirm with the developers whether a service worker / offline cache is enabled in the production build].

**This information stays on your device and is not sent to UNIS.** Importing GPS files from a connected device happens entirely inside your browser.

These storage operations are strictly necessary to provide functions you have asked for, so under ekomloven § 3-15 they do not require consent. You can delete the data at any time by clearing the site data for [PRODUCTION DOMAIN] in your browser settings. Doing so permanently removes your drawings and imported tracks, so export anything you want to keep first.

### 3.5 Contacting us and reporting issues

If you email us, we process your email address and what you write, so that we can answer you (GDPR Art. 6(1)(f)). We delete the correspondence when it is no longer needed, within [N months] at the latest, unless we have to keep it longer, for example under UNIS's archive obligations.

Bug reports and feature requests are handled on **GitHub** (<https://github.com/svalbard-watch/SWI/issues>). Anything you post there is **public**. GitHub, Inc. processes it under [GitHub's own privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement), and GitHub is a separate controller for its platform. Do not include personal or sensitive information in issues.

## 4. Hosting and processors

| Processor | Role | Location | Safeguards |
|---|---|---|---|
| Hetzner Online GmbH (Germany) | Cloud servers that host the Service, including the logs and statistics | Data centre in **Finland** (EU/EEA) | Data processing agreement under GDPR Art. 28 [**Reviewer note:** confirm that the Hetzner DPA has been signed by UNIS] |
| [Cloudflare, Inc. (USA)] — *planned, not yet in use* | [Content delivery network (CDN) and protection against attacks. If introduced, all traffic, including IP addresses, would pass through Cloudflare] | [Global network, including outside the EEA] | [DPA, EU–US Data Privacy Framework certification and/or Standard Contractual Clauses. **This row must be finalised, and the policy updated, before Cloudflare is enabled.**] |

## 5. Map layers loaded directly from data providers

Many map layers are **not** served from our servers. Your browser fetches them directly from the institution that publishes them. When you view one of these layers, or search for a place name, **your IP address, your browser type and the requested map area (or search text)** are sent straight to that provider. The provider processes this information as an **independent controller**, under its own privacy policy. UNIS does not control or receive this data.

| Provider | What is loaded directly | Location |
|---|---|---|
| Norwegian Polar Institute (geodata.npolar.no, api.npolar.no) | Topographic map, orthophotos, geology, nature reserves, traffic regulations; **place-name search** | Norway |
| Norwegian Mapping Authority / Geonorge (wms.geonorge.no) | Nautical chart | Norway |
| NVE / Varsom (gis3.nve.no, varsom.no) | Slope steepness and run-out maps; avalanche danger icons | Norway |
| Norwegian Environment Agency (kart2.miljodirektoratet.no) | Motor traffic rules, bird cliff restrictions, landing sites | Norway |
| Esri, Inc. (services.arcgisonline.com) | World Imagery satellite basemap | **USA** |
| GitHub, Inc. (raw.githubusercontent.com, avatars.githubusercontent.com) | List of contributors, references and version information in the *About* tab; contributor avatars | **USA** |
| [OTHER — e.g. photosphere image hosts] | [VERIFY] | [VERIFY] |

Layers such as the sea-ice chart, the avalanche forecast, weather observations, weather forecasts and elevation are processed or cached by UNIS and served from our own servers. For those layers, the original provider does not receive your IP address.

If you do not want your IP address sent to a particular provider, do not switch on that provider's layers. [**Reviewer note:** the Esri and GitHub requests mean the browser transfers the IP address to US companies. Assess whether informing users is enough, given that the user's browser makes these requests and the US companies are independent controllers, or whether UNIS should proxy or cache these resources, or make them opt-in.]

## 6. Sharing of data

We do not sell or rent personal data. Apart from the processors in section 4 and the direct requests described in section 5, we only share personal data when the law requires it, for example at the request of the police with a legal basis.

## 7. Transfers outside the EEA

UNIS stores and processes the data it controls inside the EEA (Finland). Transfers outside the EEA happen only:

- when your browser loads resources directly from providers in the USA (section 5); and
- [if Cloudflare is introduced, through its network (section 4), on the safeguards listed there].

## 8. Your rights

Under the GDPR you have the right to request **access** to, **correction** of, and **erasure** of your personal data, to **restrict** processing, and to **object** to processing based on legitimate interest (Art. 15–18 and 21).

Because the Service has no accounts and does not store identifiers, we will usually be unable to link log entries or statistics to you (GDPR Art. 11). If you can give us extra information that lets us find your data, for example your IP address and the time you used the Service, we will do our best to help.

To exercise your rights, contact [PRIVACY CONTACT EMAIL] or UNIS's Data Protection Officer at [DPO EMAIL]. We will answer within one month.

You may complain to the Norwegian Data Protection Authority, **Datatilsynet** (<https://www.datatilsynet.no>), but we would appreciate the chance to resolve your concern first.

## 9. Security

The Service is served only over encrypted connections (HTTPS). Access to servers and logs is limited to authorised UNIS operators. The software is open source and can be reviewed publicly. Security issues can be reported to [SECURITY CONTACT EMAIL].

## 10. Children

The Service is not aimed at children, and we do not knowingly collect information about children. We do not collect any identifying information from any user.

## 11. Changes to this policy

We will update this policy when the Service or its processing changes, for example if a CDN or a new data provider is added. The version and effective date are shown at the top. Earlier versions are available at [LINK TO VERSION HISTORY].

---

## Notes for the legal reviewer (remove before publication)

1. **Applicable law on Svalbard:** FOR-2018-06-15-876 (forskrift om behandling av personopplysninger) makes the GDPR and the Personal Data Act apply on Svalbard. GDPR Art. 56 and Chapter VII do not apply there. Confirm the current consolidated version on Lovdata.
2. **Cookies / device storage:** ekomloven § 3-15 (in force 1 January 2025) requires consent that meets the GDPR standard for storing or reading information on the user's device, unless the storage is strictly necessary for a service the user has asked for. The draft relies on that exemption for localStorage and IndexedDB (section 3.4) and on the analytics being cookie-free (section 3.3), so **no cookie banner** is planned. Confirm.
3. **Records of processing (Art. 30):** register these processing activities in UNIS's records, and consider whether a short legitimate-interest assessment should be documented for the logs, the analytics and the coordinate requests.
4. **Public body duties:** check the archive obligations (arkivlova) that apply to emails, and whether the Freedom of Information Act (offentleglova) affects the correspondence described in section 3.5.
5. **Inventory used for this draft** (taken from the source code on 15 October 2026; must be checked against the production configuration): layers loaded directly by the browser are defined in `swi-frontend/app/lib/layers.ts`. Place search is in `swi-frontend/app/services/api/npolar.ts`. GitHub-hosted metadata is loaded in `swi-frontend/app/services/api/project.ts`. Browser storage: Pinia persisted state (localStorage) and `idb-keyval` (IndexedDB, drawings). The UNIS-cached layers are the ice chart (MapProxy), avalanche forecast, MET observations and forecasts, and elevation.
