from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", page_icon="🦉", layout="wide")
st.title("🦉 Zippto Night Owl — Business Performance Dashboard")
st.caption("Night = 00:00–04:00 IST | Launch date = 28 September 2026 | Delivered, cleaned orders only")

ROOT=Path(__file__).parent
OUT=ROOT/"outputs"
answers=pd.read_csv(OUT/"answers_12_questions.csv")
summary=pd.read_json(OUT/"run_summary.json", typ="series")
city=pd.read_csv(OUT/"city_net_gmv.csv")
cm=pd.read_csv(OUT/"city_night_contribution_margin.csv")
period=pd.read_csv(OUT/"delivered_orders_since_launch.csv",parse_dates=["created_at_ist"])
period["created_at_ist"]=pd.to_datetime(period["created_at_ist"],utc=True).dt.tz_convert("Asia/Kolkata")
period["date"]=period["created_at_ist"].dt.date

a,b,c,d=st.columns(4)
a.metric("Clean delivered orders",f'{int(summary["cleaned_delivered_orders_all_weeks"]):,}')
b.metric("Orders since launch",f'{int(summary["delivered_orders_since_launch"]):,}')
c.metric("Night order share",answers.loc[answers.question_no.eq(3),"answer"].iloc[0])
d.metric("Night contribution / order",f'₹{summary["night_cm_per_order_inr"]:,.2f}')

st.subheader("12 Business Questions — Answers")
st.dataframe(answers[["question_no","business_question","answer"]],use_container_width=True,hide_index=True)

left,right=st.columns(2)
with left:
    st.subheader("Net GMV by City")
    st.bar_chart(city.set_index("city")["net_gmv_inr"])
with right:
    st.subheader("Night Contribution Margin by City")
    st.bar_chart(cm.set_index("city")["night_cm_per_order"])

st.subheader("Daily Order Trend")
daily=period.groupby(["date","period"]).size().unstack(fill_value=0)
st.line_chart(daily)

st.subheader("Night vs Day Performance")
night=period[period.period.eq("Night")]
day=period[period.period.eq("Day")]
metrics=pd.DataFrame({
    "Night":[len(night),night.gmv.mean(),night.on_time.mean()*100,night.refund_gmv.sum()/night.gmv.sum()*100],
    "Day":[len(day),day.gmv.mean(),day.on_time.mean()*100,day.refund_gmv.sum()/day.gmv.sum()*100]
},index=["Delivered orders","Average GMV (₹)","On-time (%)","Refund rate (%)"])
st.dataframe(metrics.round(2),use_container_width=True)

st.info("Interpretation: compare night and day contribution margins, repeat behavior and experiment lift together. Positive experiment lift alone does not prove profitability; night CM must also cover the fixed store-night costs.")
