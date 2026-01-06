import streamlit as st

length_disc = {"Micropenis":[0,2.74],
               "Very Small":[2.75,3.54],
               "Small":[3.54,4.33],
               "Below Average":[4.33,5.12],
               "Average":[5.12,5.91],
               "Above Average":[5.91,6.69],
               "Large":[6.69,7.48],
               "Very Large":[7.48,8.66],
               "Extreme":[8.66,9.9]
               }

girth_disc = {
    "Very Thin": [0.0, 3.10],
    "Thin": [3.10, 3.74],
    "Below Average": [3.74, 4.33],
    "Average": [4.33, 4.72],
    "Thick": [4.72, 5.31],
    "Very Thick": [5.31, 5.91],
    "Extreme Girth": [5.91, 9.90]
}

def classify(val,disc):
    for label,(low,high) in disc.items():
        if low<=val<=high:
            return label
    return 'Unclassified'

st.header("SIZE MEASUREMENT WEBSITE :sunglasses: ")

ht = st.text_input('Erect Length',placeholder='in inches')
gt = st.text_input('Erect Girth',placeholder='in inches')

if st.button("Check size"):
    ht=float(ht)
    gt=float(gt)

    l_labl = classify(ht,length_disc)
    g_labl = classify(gt,girth_disc)

    st.success(f"Length category:{l_labl}")
    st.success(f"Girth label:{g_labl}")
