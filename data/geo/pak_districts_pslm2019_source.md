# Pakistan districts matched to PSLM 2019–20

DVTE — `pak_districts_pslm2019.gpkg` (layer `districts`), `pak_districts_pslm2019_shp.zip`, `pak_districts_pslm2019_crosswalk.csv`, `pslm2019_district_codes.csv`

| Field | Value |
|---|---|
| Source | OCHA Common Operational Dataset, administrative boundaries for Pakistan (COD-AB), compiled by WFP SDI, boundaries dated 9 September 2022 (`pak_adm_wfp_20220909_GDB.gdb.zip`, layer `pak_admin3`), from https://data.humdata.org/dataset/cod-ab-pak |
| License | Creative Commons Attribution for Intergovernmental Organisations (CC BY-IGO) |
| Extracted | 2026-12-17 |
| Coverage | 133 units: the 126 PSLM 2019–20 districts of Balochistan, Khyber Pakhtunkhwa, Punjab, Sindh and Islamabad (`in_pslm = 1`); 5 Balochistan districts with no PSLM 2019–20 households (Chagai, Jhal Magsi, Musakhel, Panjgur, Zhob); and Gilgit-Baltistan and Azad Jammu and Kashmir, one unit each, which PSLM 2019–20 does not cover (`in_pslm = 0`, no `dist_code`) |
| Keys | `dist_code` (PSLM 2019–20 district code, three digits; first digit is the province: 1 KP, 2 Punjab, 3 Sindh, 4 Balochistan; Islamabad is 212), `district`, `province`, `pslm_prov` |
| Other columns | `in_pslm` (1/0), `area_km2` (computed on Equal Earth, EPSG:8857) |
| CRS | WGS 84 (EPSG:4326) longitude/latitude; project before measuring areas |
| Shapefile | Same layer and columns as the GeoPackage, for Stata (`spshape2dta`) and other tools that need a shapefile; unzip first |
| Crosswalk | `pak_districts_pslm2019_crosswalk.csv`: one row per 2022 COD district, with the PSLM code it was assigned to |
| Code list | `pslm2019_district_codes.csv`: the 126 PSLM codes, the value labels and the number of sampled households in each |
| Build script | `scripts/freeze_geo_a3.py` (needs the COD geodatabase, which is not stored here) |
| SHA-256 | `.gpkg`: `ba87892cab955058e9f3686007b36478694eb2d95c6cdfb750914d57fee96b81`; `_shp.zip`: `a0b6fe9ebf2408f5c5e948c6b2db965b735462e82975650ba2c087d88d4f716a`; crosswalk: `a22890a516435d34c78333e1e1db430c30d61ba72c22bc5276839a36d89a6275`; code list: `d48ff51a1a085d9c53d879ee4812ee2f5664a60ab214f79f3a6bbf483805b808` |
| Citation | OCHA and WFP (2022), *Pakistan – Subnational Administrative Boundaries* (COD-AB). Humanitarian Data Exchange. https://data.humdata.org/dataset/cod-ab-pak |

## How the 2022 districts were matched to the 2019–20 survey codes

Several districts were split after the survey. Their parts are dissolved back into the district the survey used:

| PSLM code | District in PSLM 2019–20 | 2022 COD districts merged |
|---|---|---|
| 107 | Chitral | Chitral Lower, Chitral Upper |
| 114 | Kohistan | Kohistan Lower, Kohistan Upper, Kolai Palas Kohistan |
| 127 | South Waziristan | South Waziristan Lower, South Waziristan Upper |
| 231 | Rawalpindi | Rawalpindi, Murree |
| 408 | Jaffarabad | Jaffarabad, Usta Mohammad |
| 416 | Lasbela | Lasbela, Hub |
| 424 | Qilla Abdullah | Killa Abdullah, Chaman |

Code 427 (Shaheed Sikandarabad) is the COD district Surab. Karachi's six survey districts match the six COD Karachi districts. All other matches differ only in spelling.

## Checks

All 126 PSLM codes match a polygon. No COD polygon is used twice. Each district lies in the province its code names. The geometry and the shared borders are valid after simplification (`shapely.coverage_simplify`, tolerance 0.004°), and the total area changes by less than 0.01 percent.

## Caution

PSLM 2019–20 covers only the four provinces and Islamabad. Gilgit-Baltistan and Azad Jammu and Kashmir are included as unsurveyed units so the map shows the whole country; they have no internal district lines. In the source file their borders with Khyber Pakhtunkhwa and Punjab do not share vertices exactly, so they are snapped to their neighbors and trimmed (the overlaps removed are under 0.001 km²). The smallest district sample is 26 households, so district estimates from the survey carry wide margins of error.
