# Billing details (for invoices)

> The `generate-invoice` skill reads this to fill the seller side of an invoice: who is billing, where payment goes, and your brand colors. Fill it once. Until a value is filled, the invoice shows a clearly-marked blank rather than a guess. Money and bank details are yours; the system never invents them.

## Seller identity

- **Entity (legal name):** [CUSTOMIZE: your registered business name]
- **Trading as:** [CUSTOMIZE: your brand name, or leave blank]
- **Trading line:** [CUSTOMIZE: the line shown under your name, e.g. trading as "Acme" · Tax ID 12345]
- **Address:** [CUSTOMIZE: billing address]
- **Phone line:** [CUSTOMIZE: phone(s), or leave blank]
- **Billing email:** [CUSTOMIZE: where invoice questions go]
- **Logo path:** [CUSTOMIZE: relative path to your logo, e.g. business/brand/logo.png; leave blank for no logo]
- **Brand name (footer):** [CUSTOMIZE: short brand name for the invoice footer]

## Bank / payment

- **Bank name:** [CUSTOMIZE]
- **Bank account name:** [CUSTOMIZE]
- **Bank account line:** [CUSTOMIZE: e.g. Account #: <your account number> · Routing #: <your routing number>]
- **Cheque payee:** [CUSTOMIZE]
- **Default VAT rate (%):** [CUSTOMIZE: e.g. 10, or 0 if you do not charge VAT]

## Brand colors (hex)

Defaults below are a neutral professional blue. Change them to your brand.

- **Primary:** #2563eb
- **Primary deep:** #1d4ed8
- **Primary light:** #eff4ff
- **Secondary:** #0891b2
- **Secondary deep:** #0e7490
- **Secondary light:** #ecfeff
