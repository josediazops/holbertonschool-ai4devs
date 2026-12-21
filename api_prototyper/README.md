# API Prototyper – Inventory API

Requirements and OpenAPI 3.0 specification for an e-commerce inventory management API. This is a design only; the API is not implemented yet.

## Files
| File | Description |
|------|-------------|
| `api_requirements.md` | Domain, users, core operations, validation rules and non-functional requirements |
| `api_specification.yaml` | OpenAPI 3.0.3 specification |
| `api_specification.json` | The same specification in JSON |

## API Overview
- **Operations:** products, stock adjustments, categories and a stock summary report (12 in total)
- **Authentication:** JWT bearer token
- **Roles:** `viewer`, `editor`, `admin`
- **Pagination:** `page` and `limit` (default 20, max 100)
- **Errors:** one shared JSON format

## Viewing the Specification
Open [Swagger Editor](https://editor.swagger.io) and paste in the contents of `api_specification.yaml`.

## AI Use
The requirements, specification and this README were generated with AI assistance (Claude).
