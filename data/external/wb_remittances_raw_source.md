# World Bank personal remittances, as downloaded

DVTE — `wb_remittances_raw/` (three CSV files)

| Field | Value |
|---|---|
| Source | World Bank, World Development Indicators, indicator BX.TRF.PWKR.DT.GD.ZS, "Personal remittances, received (% of GDP)", bulk CSV download (`API_BX.TRF.PWKR.DT.GD.ZS_DS2_en_csv_v2_11345`) |
| WDI release | Last updated 2026-12-16 (stated in the file) |
| License | CC BY 4.0 |
| Files | `API_…csv`: values, 266 rows (economies and aggregates), years 1960–2025 as wide columns, with four lines of header above the column names; `Metadata_Country_…csv`: region and income group (empty for aggregates); `Metadata_Indicator_…csv`: the definition and source note |
| Unchanged | The files are exactly as downloaded, including the header lines and the empty last column |
| Citation | World Bank (2026), *World Development Indicators*, BX.TRF.PWKR.DT.GD.ZS. https://data.worldbank.org/indicator/BX.TRF.PWKR.DT.GD.ZS |

## Caution

Skip the first four lines when reading, reshape the years from wide to long, and drop aggregates (rows whose region is empty in the country metadata). Kosovo is `XKX`. This release is newer than `wdi_multi.csv` (frozen 2026-11-10), so a few values can differ.
