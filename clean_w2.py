import re, pandas as pd
sid=2026201179
o=pd.read_csv(f"orders_{sid}.csv",dtype=str).drop_duplicates()
c=pd.read_json(f"customers_{sid}.jsonl",lines=True).drop_duplicates(subset=["customer_id"])
o["customer_id"]=o["customer_id"].astype(str).str.strip()
c["customer_id"]=c["customer_id"].astype(str).str.strip()
c["city_clean"]=c["city"].astype(str).str.strip().str.lower()
city_map={"ganja":"gəncə","gence":"gəncə","ganca":"gəncə","gəncə":"gəncə","sumgait":"sumqayıt","sumqayit":"sumqayıt","sumqayıt":"sumqayıt","baku":"bakı","baki":"bakı","bakı":"bakı","sheki":"şəki","seki":"şəki","şəki":"şəki"}
c["city_clean"]=c["city_clean"].replace(city_map)
c["email_clean"]=c["email"].fillna("missing@unknown.local").astype(str).str.strip().str.lower()
c["phone_clean"]=c["phone"].astype(str).apply(lambda s: re.sub(r"\D","",s))
o["status_clean"]=o["status"].astype(str).str.strip().str.lower()
o["amount_num"]=pd.to_numeric(o["amount"],errors="coerce")
o=o[o["amount_num"].notna()&(o["amount_num"]>0)]
o["order_date_dt"]=pd.to_datetime(o["order_date"],format="%d.%m.%Y",errors="coerce")
o=o[o["order_date_dt"].notna()&(o["order_date_dt"]<=pd.Timestamp("2026-12-31"))]
m=o.merge(c[["customer_id","city_clean","email_clean","phone_clean"]],on="customer_id",how="inner")
m["year_month"]=m["order_date_dt"].dt.to_period("M").astype(str)
m.to_parquet(f"orders_clean_{sid}.parquet",index=False)
c[["customer_id","city_clean","email_clean","phone_clean"]].to_parquet(f"customers_clean_{sid}.parquet",index=False)
print("CLEAN MERGED:", m.shape)
