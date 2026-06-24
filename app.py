import streamlit as st

st.set_page_config(
    page_title="Math Formula Calculator",
    page_icon="🧮",
    layout="centered"
)

# Initialize session state variables
if 'history' not in st.session_state:
    st.session_state.history = []
if 'a_val' not in st.session_state:
    st.session_state.a_val = ""
if 'b_val' not in st.session_state:
    st.session_state.b_val = ""

def reset_inputs():
    """Callback to reset A and B inputs"""
    st.session_state.a_val = ""
    st.session_state.b_val = ""

def clear_history():
    """Callback to clear history"""
    st.session_state.history = []

# Sidebar
with st.sidebar:
    st.header("Formula Explanation")
    st.markdown("This calculator computes the square of the sum of two numbers, based on the formula:")
    st.latex(r"(a + b)^2 = a^2 + 2ab + b^2")
    st.markdown("""
    **How it works:**
    1. Takes inputs **A** and **B**.
    2. Substitutes them into `(A + B)^2`.
    3. Calculates the sum inside the parenthesis.
    4. Squares the result to get the final answer.
    """)

st.title("🧮 Math Formula Calculator")
st.markdown("Calculate **(a + b)²** with step-by-step working out.")

# Input Section
st.subheader("Inputs")
col1, col2 = st.columns(2)
with col1:
    st.text_input("Input A", key="a_val", placeholder="Enter number for A")
with col2:
    st.text_input("Input B", key="b_val", placeholder="Enter number for B")

# Buttons
col_btn1, col_btn2, _ = st.columns([1, 1, 3])
with col_btn1:
    calculate = st.button("Calculate", type="primary", use_container_width=True)
with col_btn2:
    st.button("Reset", on_click=reset_inputs, use_container_width=True)

st.divider()

# Calculation & Results Section
if calculate:
    a_str = st.session_state.a_val.strip()
    b_str = st.session_state.b_val.strip()
    
    if not a_str or not b_str:
        st.error("Please enter values for both A and B.")
    else:
        try:
            a = float(a_str)
            b = float(b_str)
            
            # Format integers nicely
            if a.is_integer(): a = int(a)
            if b.is_integer(): b = int(b)
            
            # Logic
            sum_ab = a + b
            if isinstance(sum_ab, float) and sum_ab.is_integer():
                sum_ab = int(sum_ab)
                
            result = sum_ab ** 2
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            
            st.success("Calculation complete!")
            
            # Results and Steps Display
            st.subheader("Result & Steps")
            st.markdown(f"**Formula:** `(a+b)^2`")
            st.markdown(f"**Input A:** `{a}`")
            st.markdown(f"**Input B:** `{b}`")
            
            st.markdown("---")
            st.markdown(f"**Step 1:** `({a} + {b})^2`")
            st.markdown(f"**Step 2:** `{sum_ab}^2`")
            st.markdown(f"**Step 3:** `{result}`")
            
            st.markdown(f"### Final Answer: `{result}`")
            
            # Save to history
            st.session_state.history.append({
                'a': a,
                'b': b,
                'result': result
            })
            
        except ValueError:
            st.error("Invalid input! Please enter valid numerical values for A and B.")

# History Section
st.divider()
st.subheader("Calculation History")

if st.session_state.history:
    for idx, item in enumerate(reversed(st.session_state.history)):
        st.text(f"➜ ({item['a']} + {item['b']})² = {item['result']}")
        
    st.button("Clear History", on_click=clear_history)
else:
    st.info("No calculations in history yet.")
