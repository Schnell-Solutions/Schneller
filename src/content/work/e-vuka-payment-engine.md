---
title: "E-Vuka Payment Engine"
client: "Fintech Kenya Ltd"
service: software-web-development
year: 2025
order: 3
accent: "#2457D6"
art: ledger
summary: "A payment processing platform that lets retail agents accept, reconcile and settle mobile money and card payments from one system."
specs:
  Backend: "Django and Celery"
  Database: "PostgreSQL and Redis"
  Infrastructure: "Docker on AWS"
  Integrations: "Mobile money and card providers"
outcomes:
  - figure: "85ms"
    text: "Average response time during evening peak hours fell to 85ms."
  - figure: "99.99%"
    text: "Uptime over the first six months after launch was 99.99%."
---

## Challenge

Fintech Kenya supports a network of retail agents who collect payments on behalf of utility companies and small merchants. Its earlier system was built as a single application that processed every request one after another. Between 6 pm and 8 pm, when agent traffic peaked, requests queued up, some payments timed out, and the support team spent the following morning matching failed transactions against mobile money statements by hand. The operations team needed a platform that could keep up during peak hours, record every transaction reliably, and make reconciliation part of the system itself.

## Solution

We rebuilt the payment engine in Django, with background tasks handled by Celery so that confirmations, notifications and settlement jobs no longer block incoming requests. Transactions are stored in PostgreSQL with a unique reference for each payment, which prevents the same payment from being recorded twice when a provider retries a callback. Redis holds short-lived session and rate-limit data. We added a reconciliation module that imports provider statements, matches them against recorded transactions, and flags any difference for the finance team to review. The platform runs in Docker containers on AWS, with monitoring that alerts the team when response times or error rates rise.

## Result

Average response time during evening peak hours fell to 85ms. Uptime over the first six months after launch was 99.99%. Daily reconciliation, which previously took the finance team most of a morning, is now completed from a single report with only unmatched items needing review.
