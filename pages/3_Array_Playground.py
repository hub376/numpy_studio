import streamlit as st
import numpy as np
import ast

st.set_page_config(page_title="Array Playground", layout="wide")
st.title("🎢 Array Playground")

st.write("Input a Python list or array to explore NumPy array properties.")

array_input = st.text_area("Input Array (e.g., [[1, 2, 3], [4, 5, 6]])", "[[1, 2, 3], [4, 5, 6]]")

try:
    parsed_list = ast.literal_eval(array_input)
    arr = np.array(parsed_list)
    
    st.success("Array Successfully Parsed!")
    st.write("### Raw Array")
    st.code(repr(arr), language="python")
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Shape", str(arr.shape))
    c2.metric("Size (elements)", str(arr.size))
    c3.metric("Dimensions", str(arr.ndim))
    c4.metric("Data Type", str(arr.dtype))
    
    st.write("### Transformations")
    tab1, tab2, tab3 = st.tabs(["Transpose", "Flatten", "Ravel"])
    with tab1:
        st.code(repr(arr.T), language="python")
    with tab2:
        st.code(repr(arr.flatten()), language="python")
    with tab3:
        st.code(repr(arr.ravel()), language="python")
        
except Exception as e:
    st.error(f"Invalid input: {e}. Please enter a valid Python list.")
