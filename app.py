import streamlit as st

# Set up page layout and title
st.set_page_config(page_title="Mughal Homemade Food", page_icon="🍲", layout="centered")

# Custom CSS for the light camel background, bold text, and beautiful spacing
st.markdown(
    """
    <style>
    /* Main background color (Light Camel Shade) */
    .stApp {
        background-color: #f3e5d8;
    }
    
    /* Bold, prominent title styling */
    .mughal-title {
        font-family: 'Georgia', serif;
        font-size: 3.5rem;
        font-weight: 900;
        color: #2c1a04;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-top: 20px;
        margin-bottom: 5px;
    }
    
    /* Subtitles and taglines */
    .mughal-tagline {
        font-family: 'Georgia', serif;
        font-style: italic;
        font-size: 1.3rem;
        color: #8c6239;
        text-align: center;
        margin-bottom: 30px;
    }
    
    /* Elegant styling for your business info */
    .about-box {
        background-color: rgba(255, 255, 255, 0.4);
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        font-size: 1.2rem;
        line-height: 1.7;
        color: #4a3319;
        margin-bottom: 25px;
    }
    
    /* Card borders/containers for food items */
    .food-card {
        background-color: rgba(255, 255, 255, 0.5);
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #c19a6b;
        margin-bottom: 15px;
    }
    
    /* Footer contact card styling */
    .contact-footer {
        background-color: #2c1a04;
        color: #f3e5d8;
        padding: 25px;
        border-radius: 12px;
        text-align: center;
        margin-top: 40px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    .contact-phone {
        font-size: 1.8rem;
        font-weight: bold;
        color: #e5b869;
        letter-spacing: 1px;
        margin-top: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- HEADER SECTION ---
st.markdown('<h1 class="mughal-title">Mughal Homemade Food</h1>', unsafe_allow_html=True)
st.markdown('<p class="mughal-tagline">Authentic royal flavors, crafted lovingly at home.</p>', unsafe_allow_html=True)

st.divider()

# --- BUSINESS INFO SECTION ---
st.markdown(
    """
    <div class="about-box">
        <strong>Welcome to Our Kitchen!</strong><br>
        We are a small, passionate home business dedicated to making and providing 
        <strong>authentic desi food</strong> right to your table. We firmly believe that good food 
        starts with integrity, which is why we exclusively use <strong>pure, high-quality ingredients</strong> 
        and traditional, time-honored cooking methods. No shortcuts, no artificial additives—just true, 
        wholesome homemade flavor.
    </div>
    """, 
    unsafe_allow_html=True
)

# --- INTERACTIVE MENU SECTION ---
st.subheader("🍲 Today's Special Menu")

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        <div class="food-card">
            <h3>👑 Shahi Biryani</h3>
            <p>Fragrant long-grain basmati rice layered with tender, marinated meat and secret spices.</p>
        </div>
        """, unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="food-card">
            <h3>🔥 Murgh Malai Kebab</h3>
            <p>Melt-in-your-mouth chicken chunks marinated in rich cream, yogurt, and mild spices.</p>
        </div>
        """, unsafe_allow_html=True
    )

# --- QUICK INTERACTIVE ORDER FORM ---
st.markdown("---")
st.subheader("📨 Quick Inquiry")
st.write("Planning lunch, dinner, or a small gathering? Let us know what you're craving.")

with st.form("order_form"):
    name = st.text_input("Your Name")
    dish = st.selectbox("Select Dish", ["Shahi Biryani", "Murgh Malai Kebab", "Custom Catering Inquiry"])
    notes = st.text_area("Any special requests? (Spice level, quantities, etc.)")
    submit = st.form_submit_button("Send Request")
    
    if submit:
        st.success(f"Thank you {name}! We've received your inquiry for {dish}. Give us a call or drop a text at the number below to finalize your order!")

# --- FOOTER CONTACT SECTION ---
st.markdown(
    """
    <div class="contact-footer">
        <h3 style="margin: 0; padding: 0; color: #f3e5d8;">📞 Place Your Order Today</h3>
        <p style="margin: 5px 0 0 0; color: #b39266;">Call or WhatsApp us directly to experience authentic desi royalty:</p>
        <div class="contact-phone">03296021816</div>
    </div>
    """, 
    unsafe_allow_html=True
)
