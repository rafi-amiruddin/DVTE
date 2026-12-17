# World countries, Natural Earth 1:110m

DVTE — `world_ne110.gpkg` (layer `countries`), `world_ne110_shp.zip`

| Field | Value |
|---|---|
| Source | Natural Earth, Admin 0 – Countries, 1:110m, version 5.1.2 (`ne_110m_admin_0_countries`), from https://github.com/nvkelso/natural-earth-vector/tree/v5.1.2 |
| License | Public domain |
| Extracted | 2026-12-17 |
| Coverage | 177 units, including Antarctica |
| Columns | `ADMIN` (name), `ISO_A3`, `ISO_A3_EH`, `ADM0_A3`, `CONTINENT`, unaltered |
| CRS | WGS 84 (EPSG:4326) |
| Shapefile | Same layer and columns, for Stata (`spshape2dta`); unzip first |
| SHA-256 | `.gpkg`: `f5a15b3bd9a7a1aeef8b3936c1f5e5c4494612027350c2916b6e267ab8e6d325`; `_shp.zip`: `3bc598b65c6ce0601df7958a4b153ee79871ffdcafddbfc178122c8289ad0b90` |
| Citation | Natural Earth (2022), *Admin 0 – Countries, 1:110m*, version 5.1.2. https://www.naturalearthdata.com |

## Caution

The key columns are left as published, so joining them is part of the work. `ISO_A3` is `-99` for some units (France and Norway among them); `ISO_A3_EH` fills most of these. Kosovo is `KOS` in Natural Earth and `XKX` in World Bank files.
