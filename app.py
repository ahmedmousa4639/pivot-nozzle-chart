import streamlit as st
import pandas as pd
import math
import matplotlib.pyplot as plt

st.title("Pivot Nozzle Chart")

pivot_length = st.number_input("Pivot Length (m)", value=409.0)
spacing = st.number_input("Sprinkler Spacing (m)", value=1.9)
application_rate = st.number_input("Application Rate mm/hr", value=6.0)

rpm = st.number_input("Center RPM", value=68.0)
gear = st.number_input("Gearbox Ratio", value=52.0)

rim = st.number_input("Rim Diameter inch", value=24.0)
tire = st.number_input("Tire Width inch", value=14.9)

hours = st.number_input("Hours per cycle", value=1.0)

nozzle_table = {10:0.050,12:0.070,14:0.095,16:0.120,18:0.145,20:0.185,22:0.210,24:0.245,26:0.280,28:0.320,30:0.360}

if st.button("Calculate"):

    sidewall = tire*0.8
    od = rim + 2*sidewall
    od_m = od*0.0254

    circ = math.pi*od_m

    wheel_rpm = rpm/gear
    speed = wheel_rpm*circ

    speed_ms = speed/60

    N = int(pivot_length/spacing)

    K = (math.pi*(spacing**2)*application_rate)/3600

    data=[]
    r=[]
    depth_list=[]

    for i in range(1,N+1):

        radius=i*spacing
        flow=K*(2*i-1)

        nozzle=min(nozzle_table.items(),key=lambda x:abs(x[1]-flow))[0]

        q=nozzle_table[nozzle]

        depth=(q*hours*3600)/(spacing*speed_ms)*1000

        data.append([i,radius,q,nozzle,depth])

        r.append(radius)
        depth_list.append(depth)

    df=pd.DataFrame(data,columns=["Sprinkler","Radius m","Flow LPS","Nozzle","Depth mm"])

    st.dataframe(df)

    fig,ax=plt.subplots()

    ax.scatter([0]*len(r),r,c=depth_list)

    ax.set_title("Depth Distribution")

    st.pyplot(fig)
