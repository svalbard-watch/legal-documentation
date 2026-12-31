---
title: Privacy Policy
document: privacy_policy
language: en
version: 1.0.0
status: approved
effective_date: 2027-01-04
last_reviewed: 2026-12-22
---

# Privacy Policy

| | |
|---|---|
| **Service** | Svalbard Watch ("SWI"), at <https://svalbardwatch.no> |
| **Controller** | Universitetssenteret på Svalbard AS (UNIS), org. no. 985 204 454, P.O. Box 156, 9171 Longyearbyen, Norway |
| **Contact** | <post@unis.no> |
| **Data Protection Officer** | Ragnhild Utne, UNIS DPO / GDPR officer, <ragnhildu@unis.no> |

---

## 1. Summary

- Svalbard Watch has **no user accounts**. We do not ask for your name, email address or any other details about you.
- Your settings, drawn routes, pins and imported GPS tracks are **stored only in your browser**, on your device. They are not sent to us.
- Our servers keep **technical logs**, including IP addresses, to run and protect the Service.
- **Cloudflare** (USA) hosts our domain name system (DNS): it tells browsers where to find our servers, but your traffic to the Service does not pass through it. During an attack, or ahead of an expected peak in traffic, we may also route traffic through Cloudflare for a limited time to keep the Service available (see sections 4 and 7).
- **Only if you agree**, we collect **privacy-friendly, cookie-free statistics** ([Umami](https://umami.is), hosted by UNIS) about how the Service is used. We ask after you accept the Terms of Service, and you can change your mind at any time in the settings. Nothing is collected if your browser sends Do Not Track or Global Privacy Control. These statistics are not used to identify individual users or for advertising.
- Some map layers and contributor avatars are loaded by your browser **directly from the original provider**. Those providers receive your IP address (see section 5). The project information and legal documents shown in the Service are fetched by our servers, so GitHub does not see your IP address.
- We do not sell your data, use it for advertising, or build profiles of you.

## 2. Who is responsible

UNIS is the controller for the processing described in this policy. UNIS operates the Service through the Arctic Geophysics Department (AGF).

Most of the software behind the Service is open source and published at <https://github.com/svalbard-watch>. The code of the web app itself is not published yet. Volunteer contributors develop the software. Contributors do **not** have access to the personal data processed by the Service, unless they also work for UNIS as operators of the Service and are bound by confidentiality.

## 3. Which data we process, why, and on what legal basis

The General Data Protection Regulation (GDPR) and the Norwegian Personal Data Act (personopplysningsloven) apply to Svalbard through the regulation FOR-2018-06-15-876.

The Norwegian Electronic Communications Act (ekomloven) § 3-15 also applies. It covers both storing information on your device and reading information from it, whether or not cookies are used. Without your consent, this is allowed only when it is strictly necessary to provide a service you have asked for. Section 3.3 (usage statistics) and section 3.4 (data stored in your browser) explain what the Service reads from or stores on your device. The statistics script reads information from your device only with your consent (section 3.3).

### 3.1 Technical server logs

| | |
|---|---|
| **Data** | IP address, date and time, the requested address (URL, which can include map coordinates or a station ID), HTTP status, data volume, browser type (user agent), referring page |
| **Purpose** | Delivering the Service; keeping it secure and stable (detecting abuse, overload, and attacks, and limiting the number of requests per IP address); troubleshooting and post-breach security analysis |
| **Legal basis** | GDPR Art. 6(1)(f), legitimate interest in running a secure and functioning service |
| **Retention** | At most 30 days, after which the logs are automatically deleted. This applies to the logs of our reverse proxy and of the services behind it. |

To limit abusive traffic, our reverse proxy counts the requests from each IP address. These counters are kept in memory for a few seconds only and are not stored.

### 3.2 Location requests (coordinates)

When you ask for information about a place, for example a point forecast, the nearest stations, or the elevation profile of a route you have drawn, your browser sends the **coordinates of that place or route** to our servers so they can calculate the answer. These coordinates describe the place you are looking at, which is **not necessarily where you are**. They are not linked to your identity. They are processed only to answer the request, and they may appear in the technical logs described in section 3.1.

The Service does **not** use your device's GPS or location services.

| | |
|---|---|
| **Legal basis** | GDPR Art. 6(1)(f), legitimate interest in providing the functions you ask for |
| **Retention** | Not stored beyond the technical logs (section 3.1) and short-term technical caches. The caches keep the answer to a request for at most one hour, with no link to who asked. |

### 3.3 Usage statistics

We use Umami, an open-source analytics tool, hosted by UNIS on its own servers (section 4). We use it to understand how the Service is used, to learn which devices it is used on, and to find bugs.

**When statistics are collected.** After you accept the Terms of Service, the Service asks whether you agree to share usage statistics. Nothing is sent to Umami until you answer yes: what the Service records before your answer stays in your browser's memory, and is sent only if you say yes, or discarded if you say no. These events are limited to the start of the introduction tour and acceptance of the Terms of Service. Closing the question counts as no. If your browser sends **Do Not Track** or **Global Privacy Control**, you are not asked and nothing is collected. If what we collect changes, we ask you again.

**What is collected for each visit:**

- the parts of the Service you open (for example the map, the layer list or a weather station page), recorded as section names, never as full addresses with search parameters;
- the referring website (its domain only);
- the browser, operating system and device type, taken from the standard information every browser sends with a request (the user agent);
- the screen-size category, your browser language, and the language, theme and version of the app;
- the country, derived from your IP address;
- coarse usage events, such as your agreement to share usage statistics, the zoom-level range, the named map region (for example Longyearbyen), the public ID of a weather station, or the size range of an imported file. We never record coordinates, place names, search text, routes or file contents;
- page-performance measurements (how fast the page loads and responds) and the type of any error, so that we can find and fix bugs.

**What the statistics script does on your device.** The statistics script is loaded only once you have agreed. It then reads the following from your device (ekomloven § 3-15, see section 3): the screen size, the browser language, the address and title of the page, the referring page, and the performance measurements. It also checks one setting in your browser's storage that can switch the script off. It reads nothing else, stores nothing on your device and sets no cookies. Before anything reaches Umami, our servers remove the parts that are not collected (see the list above), such as the exact screen size and search parameters.

**Visit records.** Your IP address is not stored. It is combined with your browser details and a secret value (a salt) into a one-way code that groups the page views of one visit, so that repeated page views are not counted twice. The salt changes every month, so visits in different months cannot be linked to each other, and the code cannot be used to recognise you on other websites. Umami stores each visit as a record under that code, together with the events of the visit. Because such a record could in principle relate to one person, we treat it as personal data.

| | |
|---|---|
| **Legal basis** | Your consent: GDPR Art. 6(1)(a), and ekomloven § 3-15 for reading information from your device. Reading is limited to the items listed above. |
| **Retention** | After 13 months at the latest, visit records are automatically anonymised. The codes that group them are replaced by random values, other details are deleted, and the remaining values (page, referring website, browser, operating system, device type and country) are mixed between records of the same month, so that a record no longer describes any real visit. Overall totals stay correct and are kept to compare use over the years. |
| **Withdrawing consent** | You can withdraw your consent at any time, as easily as you gave it (GDPR Art. 7(3)): turn off **Share usage statistics** in the Service's settings, which reloads the page without the statistics script, or turn on **Do Not Track** or **Global Privacy Control** in your browser. Withdrawing consent does not affect the lawfulness of previous processing. As we are generally unable to identify individual users' visit records, we cannot normally delete them individually upon withdrawal of consent (GDPR Art. 11). These records are anonymised as described under retention. See section 8 for further information on your rights.|

### 3.4 Data stored in your browser

To work, including in the field without a network connection, the Service stores the following **on your device** using the browser's `localStorage` and `IndexedDB`:

- your settings (language, theme, units, selected and ordered map layers, panel positions);
- which version of the Terms of Service you accepted and on which day, and whether you finished the introduction tour;
- your answer to the usage statistics question (section 3.3), with the day of your answer and the version of the question;
- routes, areas and pins you draw, trip plans and GPS tracks you import (for example from a Garmin device);
- copies of maps and data kept by your browser's normal cache.

**This information stays on your device and is not sent to UNIS**, with one exception: if you agree to share usage statistics, that agreement is recorded as one of the usage events in section 3.3. If you say no, nothing is sent. Importing GPS files from a connected device happens entirely inside your browser.

These storage operations are strictly necessary to provide functions you have asked for, so under ekomloven § 3-15 they do not require consent. You can delete the data at any time by clearing the site data for svalbardwatch.no in your browser settings. Doing so permanently removes your drawings and imported tracks, so export anything you want to keep first.

### 3.5 Contacting us and reporting issues

If you email us at <post@unis.no>, we process your email address and what you write, so that we can answer you (GDPR Art. 6(1)(f)). We delete the correspondence when it is no longer needed, within 12 months at the latest, unless we have to keep it longer, for example under UNIS's archive obligations.

Bug reports and feature requests are handled on **GitHub** (<https://github.com/svalbard-watch/SWI/issues>). Anything you post there is **public**. GitHub, Inc. processes it under [GitHub's own privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement), and GitHub is a separate controller for its platform. Do not include personal or sensitive information in issues.

## 4. Hosting and processors

| Processor | Role | Location | Safeguards |
|---|---|---|---|
| Hetzner Online GmbH (Germany) | Cloud servers that host the Service, including the logs and statistics, with automatic network-level protection against denial-of-service (DDoS) attacks. In normal operation, traffic reaches our servers directly, through our own reverse proxy (Traefik), with no CDN or other intermediary | Data centre in **Finland** (EU/EEA) | Data processing agreement under GDPR Art. 28 |
| Cloudflare, Inc. (USA), **DNS** | Hosts the domain name system (DNS) of the Service, so that browsers can find our servers. It answers the lookups made by your DNS resolver (usually your internet provider's) and sees the resolver's address and the name looked up, not normally your own IP address. Your traffic to the Service does not pass through Cloudflare | Worldwide network; company in the **USA** | Data processing agreement under GDPR Art. 28; EU–US Data Privacy Framework; Standard Contractual Clauses in the agreement as a fallback |
| Cloudflare, Inc. (USA), **reverse proxy, temporary use only** | Protection against attacks and traffic peaks (reverse proxy, content delivery network, DDoS protection, basic web application firewall). Off in normal operation, see below | Worldwide network; company in the **USA** | Data processing agreement under GDPR Art. 28; EU–US Data Privacy Framework; Standard Contractual Clauses in the agreement as a fallback |

**Cloudflare DNS.** The legal basis is GDPR Art. 6(1)(f): our legitimate interest in making the Service reachable under its domain name.

**Cloudflare as a reverse proxy, temporary use only.** In normal operation, your traffic does not pass through Cloudflare. We may switch the proxy on when an attack or abnormal traffic threatens the availability of the Service, or ahead of an expected peak in load (for example a major release, a workshop or an event), and we switch it off when it is no longer needed. While it is on, all traffic to the Service passes through Cloudflare. Cloudflare decrypts the connection (TLS) and processes your IP address, the request metadata listed in section 3.1, and the content of your requests, for example the coordinates in a location request (section 3.2). Cloudflare keeps this data for its own retention periods, and on the plan we use, the processing can take place in any Cloudflare data centre worldwide. We do not turn on Cloudflare's optional features, such as its web analytics. The legal basis is GDPR Art. 6(1)(f): our legitimate interest in keeping the Service available and secure (see also GDPR Art. 32).

**Cloudflare's own processing.** For both uses, Cloudflare also processes some data about the lookups and the traffic, such as IP addresses, request metrics and signs of attacks, as an independent controller, to operate and secure its own network. This is described in [Cloudflare's privacy policy](https://www.cloudflare.com/privacypolicy/), and UNIS does not control it.

## 5. Map layers loaded directly from data providers

Many map layers are **not** served from our servers. Your browser fetches them directly from the institution that publishes them. When you view one of these layers, or search for a place name, **your IP address, your browser type and the requested map area (or search text)** are sent straight to that provider. The provider processes this information as an **independent controller**, under its own privacy policy. UNIS does not control or receive this data.

| Provider | What is loaded directly | Location |
|---|---|---|
| Norwegian Polar Institute (geodata.npolar.no, api.npolar.no) | Topographic map, orthophotos, geology; **place-name search** | Norway |
| Norwegian Mapping Authority / Geonorge (wms.geonorge.no) | Nautical chart | Norway |
| NVE / Varsom (gis3.nve.no, varsom.no) | Slope steepness and run-out maps; avalanche danger icons | Norway |
| NVE / Varsom Regobs (api.regobs.no) | Snow and landslide observations, including photos | Norway |
| Norwegian Environment Agency (kart.miljodirektoratet.no, kart2.miljodirektoratet.no) | Protected areas, access bans, motor traffic rules, bird cliff restrictions, landing sites | Norway |
| Zenodo, operated by CERN (zenodo.org) | Photosphere (360°) images from Svalbox | Switzerland (CERN) |
| The Living Ice Project (static.livingiceproject.com) | Photosphere (360°) images from the Living Ice Project | Norway |
| GitHub, Inc. (avatars.githubusercontent.com) | Contributor avatars in the *About* tab | **USA** |

Layers such as the sea-ice chart, the avalanche forecast, weather observations, weather forecasts, elevation, the World Imagery satellite basemap from Esri and the photosphere descriptions (metadata) are processed or cached by UNIS and served from our own servers. The *About* tab data (list of contributors, references and version information) and the legal documents are published on GitHub, but fetched and cached by our servers, so GitHub receives requests from our servers only, never your IP address. For all of these, the original provider does not receive your IP address. The photosphere images themselves are not served by UNIS: they are loaded directly from the hosts listed above.

**Observations from Varsom Regobs.** When you switch on the Regobs layer, your browser also sends the time period and the type of observations you want to see, and the ID of any observation you open. The observations are reported by users of Regobs and published by NVE. They can contain personal data about the observer or other people: a nickname, a competence level, the time and place of the observation, text and photos. The Service shows this information as Regobs publishes it, and UNIS does not store a copy on its servers. If you want an observation about you to be corrected or deleted, use Regobs or contact NVE (see [NVE's privacy policy](https://www.nve.no/nves-personvernerklaering/), in Norwegian).

If you do not want your IP address sent to a particular provider, do not switch on that provider's layers.

## 6. Sharing of data

We do not sell or rent personal data. Apart from the processors in section 4 and the direct requests described in section 5, we only share personal data when the law requires it, for example at the request of the police with a legal basis.

## 7. Transfers outside the EEA

In normal operation, UNIS stores and processes the data it controls inside the EEA (Finland). Transfers outside the EEA happen only:

- when your browser loads resources directly from providers in the USA (section 5): the contributor avatars hosted by GitHub (USA), and the photosphere images hosted by Zenodo at CERN (Switzerland, a country the European Commission recognises as providing an adequate level of data protection);
- for the DNS lookups of our domain, which Cloudflare's worldwide network answers (section 4). Cloudflare receives the address of your DNS resolver, not normally your own, under the same transfer basis as below;
- while the Cloudflare proxy is switched on for a limited time (section 4): your requests are then processed by Cloudflare, Inc. (USA) under the EU–US Data Privacy Framework, with the Standard Contractual Clauses in Cloudflare's data processing agreement as a fallback.

## 8. Your rights

Under the GDPR you have the right to request **access** to, **correction** of, and **erasure** of your personal data, to **restrict** processing, and to **object** to processing based on legitimate interest (Art. 15–18 and 21). Where we rely on your consent (the usage statistics, section 3.3), you may **withdraw** it at any time (Art. 7(3)); this does not affect what was processed before.

Because the Service has no accounts and the statistics do not store your IP address, we will usually be unable to link log entries or statistics to you (GDPR Art. 11). If you can give us extra information that lets us find your data, for example your IP address and the time you used the Service, we will do our best to help.

To exercise your rights, contact <post@unis.no> or UNIS's Data Protection Officer, Ragnhild Utne, at <ragnhildu@unis.no>. We will respond to your request within one month of receipt. If an extension is necessary under GDPR Art. 12(3), we will inform you within that period and explain the reasons for the extension.

You may complain to the Norwegian Data Protection Authority, **Datatilsynet** (<https://www.datatilsynet.no>), but we would appreciate the chance to resolve your concern first.

## 9. Security

The Service is served only over encrypted connections (HTTPS), and browsers are told to use only HTTPS for it (HSTS). Only the ports the Service needs are open to the internet, and plain HTTP only redirects to HTTPS. Our hosting provider filters denial-of-service (DDoS) attacks at network level, and our reverse proxy limits the number of requests per IP address. During attacks or expected traffic peaks, we may also use Cloudflare's protection (section 4). Administration interfaces are protected by strong passwords and two-factor authentication. Access to servers and logs is limited to authorised UNIS operators. Most of the software is open source and can be reviewed publicly (section 2). Report security issues privately through GitHub's private vulnerability reporting (<https://github.com/svalbard-watch/SWI/security/advisories/new>), not in a public issue.

## 10. Children

The Service is not aimed at children, and we do not knowingly collect information about children. We do not collect any identifying information from any user.

## 11. Changes to this policy

We will update this policy when the Service or its processing changes, for example if a new processor or a new data provider is added. Before we add any other external security or content delivery service, or other traffic filtering that processes your data differently, we will update this policy. The version and effective date are shown at the top. Earlier versions are available at <https://github.com/svalbard-watch/legal-documentation/releases>.
