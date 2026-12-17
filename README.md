# Car Publisher (Auto Sell)

A local automotive inventory and listing workflow application. Enter vehicle information once, prepare platform-specific listings, choose destinations explicitly, and track publication jobs and manual follow-up.

## Capabilities

- Vehicle records, VIN enrichment, photos and description templates.
- Destination selection, duplicate checks and preflight validation.
- Persistent publication batches, job status, retry and pause/resume controls.
- Sequential browser workflow for selected Facebook groups and Nextdoor; prepared mobile handoff for OfferUp.
- Human intervention for account checks, CAPTCHA, verification and other platform requirements; no bypass.

## Screenshots

Captured from the original Next.js frontend in an isolated local copy, using synthetic API responses. Vehicles, prices, counts and publication statuses are examples only. Social accounts were disconnected; all non-demo network requests and writes were blocked. No listings were sent, no AI services or live backend were used, and no vehicle photos or real VINs were included.

### Dashboard
![Dashboard](screenshots/01-dashboard.png)

### Inventory
![Inventory](screenshots/02-vehicle-inventory.png)

### Publication center
![Publication center](screenshots/03-publication-center.png)

### Vehicle entry
![Vehicle entry](screenshots/04-new-vehicle.png)

### Destination selection and preflight

![Destination selection and preflight](screenshots/05-publication-destinations.png)

### Platform description templates

![Platform description templates](screenshots/06-description-templates.png)

All accounts are disconnected; the preflight deliberately blocks publishing. Templates are illustrative and were not saved to production.

## Architecture

```mermaid
flowchart LR
    A[Next.js UI] --> B[FastAPI]
    B --> C[(PostgreSQL)]
    B --> D[Publication queue]
    D --> E[Sequential worker]
    E --> F[Manual action or selected destination]
    E --> C
```

## Selected code

[Vehicle request schema](samples/vehicle_schema.py): original Pydantic validation excerpt for vehicle records. It references private application enums and is not standalone.

## Stack

TypeScript · React · Next.js · Python · FastAPI · PostgreSQL · Playwright · Pydantic

## Repository scope

Technical portfolio only. The production application, browser profiles, platform sessions, private worker logic, credentials, real inventory, photos and stored logs are excluded.
