import streamlit as st

st.set_page_config(page_title="Function Explorer")
st.title("🔎 NumPy Function Explorer")

funcs = {
    "np.reshape": "Gives a new shape to an array without changing its data.",
    "np.flatten": "Return a copy of the array collapsed into one dimension.",
    "np.zeros": "Return a new array of given shape and type, filled with zeros.",
    "np.arange": "Return evenly spaced values within a given interval.",
    "np.linspace": "Return evenly spaced numbers over a specified interval."
}

selected = st.selectbox("Select Function", list(funcs.keys()))

st.subheader(f"Function: `{selected}`")
st.write(funcs[selected])

if selected == "np.reshape":
    st.code("import numpy as np\narr = np.array([1, 2, 3, 4, 5, 6])\nreshaped = np.reshape(arr, (2, 3))\nprint(reshaped)")
elif selected == "np.flatten":
    st.code("import numpy as np\narr = np.array([[1, 2], [3, 4]])\nprint(arr.flatten())")
elif selected == "np.zeros":
    st.code("import numpy as np\nprint(np.zeros((3, 3)))")
elif selected == "np.arange":
    st.code("import numpy as np\nprint(np.arange(0, 10, 2))")
elif selected == "np.linspace":
    st.code("import numpy as np\nprint(np.linspace(0, 1, 5))")
