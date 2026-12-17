"""Build pak_districts_pslm2019.gpkg: OCHA COD-AB (WFP, 2022) district polygons
merged back to the 126 districts of PSLM 2019-20, with a crosswalk."""
import re
import difflib
import pandas as pd
import geopandas as gpd
import shapely

import sys
# Usage: python scripts/freeze_geo_a3.py PATH/TO/pak_admin_boundaries.gdb
# The geodatabase is the OCHA COD-AB for Pakistan (WFP SDI, 2022) from
# https://data.humdata.org/dataset/cod-ab-pak ; it is not stored in this repository.
SRC = sys.argv[1]
OUT = "data/geo"

# ---- PSLM 2019-20 district codes and names (value labels of dist_code) ----
pslm = pd.read_csv("data/geo/pslm2019_district_codes.csv")[["dist_code", "pslm_name"]]
assert len(pslm) == 126, len(pslm)

# ---- COD-AB districts in the four provinces and Islamabad ----
cod = gpd.read_file(SRC, layer="pak_admin3")
cod = cod[cod["adm1_name"].isin(["Balochistan", "Khyber Pakhtunkhwa", "Punjab", "Sindh", "Islamabad"])]
cod = cod[["adm3_pcode", "adm3_name", "adm1_name", "geometry"]].reset_index(drop=True)

# ---- crosswalk: PSLM code -> COD district name(s) ----
# Default: the COD name with the same spelling after normalisation; explicit
# entries handle spelling differences and districts split after 2019-20.
explicit = {
    102: ["Bajaur"], 104: ["Batagram"], 105: ["Buner"], 106: ["Charsadda"],
    107: ["Chitral Lower", "Chitral Upper"],
    114: ["Kohistan Lower", "Kohistan Upper", "Kolai Palas Kohistan"],
    117: ["Dir Lower"], 127: ["South Waziristan Lower", "South Waziristan Upper"],
    131: ["Tor Ghar"], 132: ["Dir Upper"],
    204: ["Bhakkar"], 207: ["Dera Ghazi Khan"], 212: ["Islamabad"], 213: ["Jhelum"],
    224: ["Muzaffargarh"], 231: ["Rawalpindi", "Murree"], 236: ["Toba Tek Singh"],
    237: ["Vehari"],
    307: ["Central Karachi"], 308: ["East Karachi"], 309: ["Malir Karachi"],
    310: ["South Karachi"], 311: ["West Karachi"], 314: ["Korangi Karachi"],
    317: ["Mirpur Khas"], 318: ["Naushahro Feroze"], 320: ["Kambar Shahdad Kot"],
    321: ["Shaheed Benazir Abad"], 325: ["Tando Allahyar"], 329: ["Umer Kot"],
    408: ["Jaffarabad", "Usta Mohammad"], 410: ["Kachhi"], 412: ["Kech"],
    416: ["Lasbela", "Hub"], 420: ["Nasirabad"], 424: ["Killa Abdullah", "Chaman"],
    425: ["Killa Saifullah"], 427: ["Surab"], 429: ["Sibi"],
}
prov_of = {1: "Khyber Pakhtunkhwa", 2: "Punjab", 3: "Sindh", 4: "Balochistan"}

def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())

rows = []
for code, name in pslm.itertuples(index=False):
    targets = explicit.get(code)
    if targets is None:
        hits = cod.loc[cod["adm3_name"].map(norm) == norm(name), "adm3_name"].tolist()
        assert len(hits) == 1, (code, name, hits)
        targets = hits
    for t in targets:
        rows.append({"dist_code": code, "pslm_name": name, "cod_name": t})
xw = pd.DataFrame(rows).merge(cod[["adm3_name", "adm3_pcode", "adm1_name"]],
                              left_on="cod_name", right_on="adm3_name", how="left")

# ---- checks ----
assert xw["adm3_pcode"].notna().all(), xw[xw["adm3_pcode"].isna()]
assert xw["adm3_pcode"].is_unique, "a COD district is assigned to two PSLM codes"
assert set(pslm["dist_code"]) == set(xw["dist_code"])
# province of every COD polygon agrees with the PSLM code's first digit
xw["pslm_prov"] = xw["dist_code"] // 100
bad = xw[(xw["adm1_name"] != xw["pslm_prov"].map(prov_of)) & (xw["dist_code"] != 212)]
assert bad.empty, bad
unmatched = cod[~cod["adm3_pcode"].isin(xw["adm3_pcode"])]
xw["similarity"] = [round(difflib.SequenceMatcher(None, norm(a), norm(b)).ratio(), 2)
                    for a, b in zip(xw["pslm_name"], xw["cod_name"])]

# ---- dissolve to PSLM districts; keep unsurveyed districts as their own units ----
g = cod.merge(xw[["adm3_pcode", "dist_code"]], on="adm3_pcode", how="left")
surveyed = g[g["dist_code"].notna()].dissolve(by="dist_code", as_index=False,
                                             aggfunc={"adm1_name": "first"})
surveyed["dist_code"] = surveyed["dist_code"].astype(int)
surveyed = surveyed.merge(pslm, on="dist_code")
surveyed["in_pslm"] = 1
extra = g[g["dist_code"].isna()].copy()
extra["pslm_name"] = extra["adm3_name"].str.lower()
extra["in_pslm"] = 0
out = pd.concat([surveyed, extra[["adm1_name", "pslm_name", "in_pslm", "geometry"]]],
                ignore_index=True)
out = gpd.GeoDataFrame(out, geometry="geometry", crs=cod.crs)

# ---- Gilgit-Baltistan and Azad Jammu and Kashmir: outside PSLM 2019-20 ----
# Added as one gray unit each (in_pslm = 0) so the map shows Pakistan's
# familiar outline; no district lines inside them, and no other areas added.
regions = {"Gilgit Baltistan": "Gilgit-Baltistan", "Azad Kashmir": "Azad Jammu and Kashmir"}
reg = gpd.read_file(SRC, layer="pak_admin3")
reg = reg[reg["adm1_name"].isin(regions)].dissolve(by="adm1_name", as_index=False)
reg = reg[["adm1_name", "geometry"]].to_crs(cod.crs)
# In the source file their borders with KP and Punjab do not share vertices
# exactly (overlaps under 0.001 km2): snap to the neighbors, then trim.
rest = shapely.union_all(out.geometry.values)
fixed = []
for g in reg.geometry:                      # one after the other, so the second
    g = shapely.snap(g, rest, 1e-4).difference(rest)   # also fits the first
    fixed.append(g)
    rest = shapely.union(rest, g)
reg["geometry"] = fixed
reg["pslm_name"] = reg["adm1_name"].map(regions)
reg["in_pslm"] = 0
out = gpd.GeoDataFrame(pd.concat([out, reg], ignore_index=True), geometry="geometry", crs=cod.crs)

out["district"] = out["pslm_name"].str.title()
out["province"] = out["adm1_name"].replace(regions)
is_reg = out["adm1_name"].isin(regions)
out.loc[is_reg, "district"] = out.loc[is_reg, "pslm_name"]
out["pslm_prov"] = (out["dist_code"] // 100).astype("Int64")
out["area_km2"] = (out.to_crs("EPSG:8857").area / 1e6).round(0)

# ---- simplify while keeping shared borders identical ----
out["geometry"] = shapely.coverage_simplify(out.geometry.values, tolerance=0.004)
out["dist_code"] = out["dist_code"].astype("Int64")
out = out[["dist_code", "district", "province", "pslm_prov", "in_pslm", "area_km2", "geometry"]]
out = out.sort_values(["in_pslm", "dist_code"], ascending=[False, True]).reset_index(drop=True)

xw_out = xw[["dist_code", "pslm_name", "cod_name", "adm3_pcode", "adm1_name", "similarity"]]
xw_out = xw_out.rename(columns={"adm3_pcode": "cod_pcode", "adm1_name": "cod_province"})

if __name__ == "__main__":
    import os
    out.to_file(f"{OUT}/pak_districts_pslm2019.gpkg", layer="districts", driver="GPKG")
    xw_out.to_csv(f"{OUT}/pak_districts_pslm2019_crosswalk.csv", index=False)
    print("PSLM codes:", len(pslm), "| COD polygons used:", xw["adm3_pcode"].nunique(),
          "| output units:", len(out), "| surveyed:", int(out["in_pslm"].sum()))
    print("Unsurveyed COD districts:", unmatched["adm3_name"].tolist())
    print("Merged (split after 2019-20):",
          xw.groupby("dist_code").filter(lambda d: len(d) > 1).groupby("pslm_name")["cod_name"].apply(list).to_dict())
    print("Lowest name similarity:")
    print(xw_out.sort_values("similarity").head(12).to_string(index=False))
