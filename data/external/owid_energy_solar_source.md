# Our World in Data energy data: solar extract

DVTE — `owid_energy_solar.csv`

| Field | Value |
|---|---|
| Source | Our World in Data, *Energy dataset* (`owid-energy-data.csv`), https://github.com/owid/energy-data |
| License | CC BY 4.0 |
| Extracted | 2026-12-17 |
| Rows | 23,377 (every row of the source file), years 1900–2025 |
| Columns | `country`, `year`, `iso_code`, `population`, `electricity_generation` (TWh), `solar_electricity` (TWh), `solar_share_elec` (% of electricity), values unaltered |
| SHA-256 | `35775d31666208e3f7f9e2efc8092e7c0278226ed1f0970f98cd22c8cb406d0a` |
| Citation | Our World in Data (2026), *Energy dataset*, based on Ember and the Energy Institute *Statistical Review of World Energy*. https://github.com/owid/energy-data |

## Caution

Regional and income aggregates (World, Africa, "Upper-middle-income countries", Ember and EI regions) are kept as rows and have an empty `iso_code`. Remove them before mapping.
