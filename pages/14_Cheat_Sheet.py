import streamlit as st

st.set_page_config(page_title="Cheat Sheet")
st.title("📝 NumPy Cheat Sheet")

st.markdown('''
### Array Creation
- `np.array([1,2,3])`: 1D array
- `np.zeros((2,2))`: 2x2 zeros
- `np.ones((2,2))`: 2x2 ones
- `np.eye(3)`: 3x3 Identity matrix
- `np.arange(10)`: Array 0 to 9

### Indexing & Slicing
- `arr[0]`: First element
- `arr[1:5]`: Elements index 1 to 4
- `arr[::-1]`: Reverse array
- `arr[arr > 5]`: Boolean indexing

### Math & Stats
- `np.mean(arr)`: Mean
- `np.std(arr)`: Standard deviation
- `np.dot(a, b)`: Dot product
- `np.sum(arr, axis=0)`: Sum over columns
''')
