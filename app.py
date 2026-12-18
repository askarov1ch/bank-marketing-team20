import streamlit as st
from engine import load, predict

st.set_page_config(page_title="Bank Marketing • DreamTeam", layout="wide")
st.html("""<style>
.stMainBlockContainer{max-width:1130px;padding-top:3.6rem}
header[data-testid=stHeader]{background:transparent;height:2.6rem}
.brand{font-size:12px;font-weight:700;letter-spacing:1.6px;color:#007959}
.hero{background:linear-gradient(115deg,#092440,#123f57);padding:24px 28px;border-radius:18px;color:#e0eef5}
.hero h1{color:white;font-size:clamp(25px,4vw,38px);padding:6px 0;letter-spacing:-1px}
.hero .brand{color:#77e6ba}
[data-testid=stMetric]{background:#f2f7fa;border-radius:14px;padding:18px}
[data-testid=stTabs] button p{font-weight:600}
@media(max-width:640px){.hero{padding:16px}.stMainBlockContainer{padding:3rem 1rem}
[data-testid=stTabs] button p{font-size:13px}}
</style>""")
st.html("""<div class="hero"><div class="brand">KBTU &nbsp; / &nbsp; DREAMTEAM &nbsp; · &nbsp; 20</div>
<h1>Bank Marketing Prediction</h1>Estimate whether a client will subscribe to a term deposit using their profile and campaign history.</div>""")


@st.cache_resource
def bundle():
    return load()


b = bundle()
fields = "age job marital education balance default housing loan contact day month campaign pdays previous poutcome".split()
labels = ["Age (years)", "Job", "Marital status", "Education", "Annual balance (€)",
          "Credit in default", "Housing loan", "Personal loan", "Contact channel",
          "Day of month", "Month", "Campaign contacts", "Days since contact", "Previous contacts", "Past outcome"]
profiles = [
    [35,"technician","married","secondary",500,"no","yes","no","cellular",10,"may",2,-1,0,"unknown"],
    [41,"management","single","secondary",1138,"no","no","no","cellular",31,"jul",18,-1,0,"unknown"],
    [42,"management","married","tertiary",1205,"no","no","no","telephone",15,"mar",1,188,2,"success"]
]


def apply_profile(i):
    st.session_state.update(dict(zip(fields, profiles[i])))


if "age" not in st.session_state:
    apply_profile(0)

main, perf, insights = st.tabs(["Prediction", "Model Performance", "Dataset Insights"])
with main:
    with st.container(horizontal=True, vertical_alignment="center"):
        st.markdown("**Try a demo profile**")
        st.button("A · First campaign", on_click=apply_profile, args=(1,))
        st.button("B · Returning client", on_click=apply_profile, args=(2,))
    with st.container(border=True):
        for start, end, title in [(0,8,"01   Client profile"), (8,12,"02   Current campaign"), (12,15,"03   Contact history")]:
            st.html(f'<div class="brand">{title.upper()}</div>')
            for j in range(start,end,4):
                cols = st.columns(min(4,end-j))
                for i, col in enumerate(cols,j):
                    k = fields[i]
                    if k in b["limits"]:
                        col.number_input(labels[i], *b["limits"][k], key=k, step=1,
                                         help="Use −1 if never contacted before." if k=="pdays" else None)
                    else:
                        options = "jan feb mar apr may jun jul aug sep oct nov dec".split() if k=="month" else b["levels"][k]
                        col.selectbox(labels[i], options, key=k, format_func=str.capitalize)
        st.caption("No earlier campaign? Use −1 days, 0 previous contacts and Unknown.")
        row = {k:st.session_state[k] for k in fields}
        with st.container(horizontal=True):
            go = st.button("Predict", type="primary", width=175)
            st.button("Reset", on_click=apply_profile, args=(0,))
        if go:
            label, p = predict(row,b)
            (st.success if label else st.info)("Yes — likely to subscribe" if label else "No — unlikely to subscribe")
            st.progress(p, text=f"Yes probability · {p:.0%}")
            st.write(f"{round(5*p)} of the 5 nearest training clients subscribed. The majority vote sets the result.")
            st.caption("This model probability is not a guarantee. KNN missed about 80% of actual subscribers in the report.")
with perf:
    st.subheader("Model Performance")
    st.caption("Week 4 Report · Test set · Positive class = Yes")
    for c, name, v in zip(st.columns(3), ["KNN accuracy","KNN recall","KNN F1"], ["88.7%","19.7%","0.290"]):
        c.metric(name,v)
    st.table({"Model":["Logistic Regression","KNN (k = 5)","Decision Tree"],
              "Accuracy":["0.893","0.887","0.893"],"Precision":["0.664","0.553","0.691"],
              "Recall":["0.178","0.197","0.150"],"F1":["0.280","0.290","0.247"]})
    st.write("KNN had the highest F1 and recall. At 19.7% recall, it still missed most subscribers.")
    st.caption("Rebuilt from Week 3 code and UCI data. Reproduction scores in the same order as the columns above · " +
               " / ".join(f"{s:.3f}" for s in b["scores"]))
with insights:
    st.subheader("Dataset Insights")
    for c, name, v in zip(st.columns(3), ["Clients","No","Yes"], ["45,211","39,922","5,289"]):
        c.metric(name,v)
    st.progress(5289/45211, text="All clients · 11.7% Yes")
    st.progress(.6473, text="Successful previous campaign · 64.7% Yes")
    st.write("The classes are strongly imbalanced. Always predicting No would give 88.3% accuracy and find zero subscribers.")
    st.caption("Source · UCI Bank Marketing / bank-full.csv. The group rate does not establish cause.")
st.caption("KBTU   ·   Introduction to Machine Learning   /   Team 20   ·   Otemis Almas & Baktygerey Kamshat   /   KNN · k = 5")
