---
title: base64/base64url vs säkerhet (security) och path traversal
date: 2026-08-18
tags: [encoding, security, base57]
---

## TL;DR
base64/base64url är **inte** en säkerhetsmekanism. Det är ett **kodningsformat (encoding format)** för att göra binärdata textsäker — ingen kryptering, ingen validering.

## base64 vs base64url
Samma algoritm (bitpackning, 3 bytes → fyra 6-bitars block). Enda skillnaden är alfabetet:

| | base64 | base64url |
|---|---|---|
| tecken 62/63 | `+` `/` | `-` `_` |
| padding | `=` | oftast borttaget |

Anledning: `+ / =` har egen betydelse i URL:er (mellanslag, path-separator, query-delimiter) och kräver annars **procentkodning (percent-encoding)**. Ingen skillnad i hastighet — samma bitpackning.

## Path traversal
**Path traversal (katalog-hopp)** = angripare smyger in `../../etc/passwd` i en sökväg för att komma åt filer utanför avsett område.

base64/base64url skyddar inte mot detta direkt. Det som *råkar* hjälpa: en base64url-kodad sträng innehåller aldrig `/` eller `..`, så en traversal-sekvens kan inte gömmas i den kodade delen. Det är en bieffekt av teckenuppsättningen — inte ett designat skydd.

**Riktigt skydd kräver alltid**, oavsett kodning:
- Validera/**normalisera (canonicalize)** sökvägen på servern
- Whitelista tillåtna kataloger/filnamn
- Aldrig lita på klient-input som direkt filsystemsökväg

## Relevans för base57
Samma resonemang gäller [[base57]] (egen bas-59-encoding i det här repot): URL-safe alfabete, men ingen inbyggd säkerhetsfunktion.
