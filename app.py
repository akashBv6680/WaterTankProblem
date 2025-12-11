import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageDraw

st.set_page_config(
    page_title="💧 Water Tank Problem",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        .main {
            padding-top: 2rem;
        }
    </style>
    """, unsafe_allow_html=True)

st.title("💧 Water Tank Problem Solver")
st.markdown("Calculate units of water trapped between blocks")

st.sidebar.markdown("### 📝 Input Settings")

# Input method selection
input_method = st.sidebar.radio(
    "Choose input method:",
    ["Text Input (Comma-separated)", "Individual Sliders"]
)

if input_method == "Text Input (Comma-separated)":
    heights_input = st.sidebar.text_input(
        "Enter block heights (comma-separated):",
        value="0,4,0,0,0,6,0,6,4,0",
        help="Example: 0,4,0,0,0,6,0,6,4,0"
    )
    try:
        heights = [int(h.strip()) for h in heights_input.split(',')]
        if not heights:
            st.error("Please enter at least one number")
            st.stop()
    except ValueError:
        st.error("Invalid input! Please enter numbers separated by commas.")
        st.stop()
else:
    num_blocks = st.sidebar.slider("Number of blocks:", 1, 20, 10)
    heights = []
    st.sidebar.markdown("### Block Heights")
    for i in range(num_blocks):
        h = st.sidebar.slider(f"Block {i}", 0, 10, 5, key=f"block_{i}")
        heights.append(h)

# Calculate water trapped
def calculate_water(heights):
    n = len(heights)
    if n <= 2:
        return 0, [(i, 0) for i in range(n)]
    
    water = 0
    water_at_pos = []
    
    for i in range(n):
        # Find max height on left
        left_max = max(heights[:i+1]) if i >= 0 else 0
        # Find max height on right
        right_max = max(heights[i:]) if i < n else 0
        
        # Water trapped at position i
        water_trapped_here = max(0, min(left_max, right_max) - heights[i])
        water += water_trapped_here
        water_at_pos.append((i, water_trapped_here))
    
    return water, water_at_pos

total_water, water_details = calculate_water(heights)

# Display metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("💧 Total Water Trapped", f"{total_water} units")
with col2:
    st.metric("🧱 Number of Blocks", len(heights))
with col3:
    st.metric("📏 Max Height", max(heights) if heights else 0)

st.markdown("---")

# Create visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Plot 1: Bar chart with water
colors = ['#764ba2' if heights[i] > 0 else '#ddd' for i in range(len(heights))]
ax1.bar(range(len(heights)), heights, color=colors, label='Blocks', edgecolor='black', linewidth=1.5)

# Add water visualization
for i in range(len(heights)):
    left_max = max(heights[:i+1]) if i >= 0 else 0
    right_max = max(heights[i:]) if i < len(heights) else 0
    water_height = min(left_max, right_max) - heights[i]
    if water_height > 0:
        ax1.bar(i, water_height, bottom=heights[i], color='#667eea', alpha=0.6, label='Water' if i == 0 else '')

ax1.set_xlabel('Block Index', fontsize=12, fontweight='bold')
ax1.set_ylabel('Height', fontsize=12, fontweight='bold')
ax1.set_title('Block Heights & Trapped Water', fontsize=14, fontweight='bold')
ax1.grid(axis='y', alpha=0.3)
ax1.legend()

# Plot 2: Water trapped per position
positions = [item[0] for item in water_details]
water_trapped = [item[1] for item in water_details]
ax2.bar(positions, water_trapped, color='#667eea', alpha=0.7, edgecolor='black', linewidth=1.5)
ax2.set_xlabel('Block Index', fontsize=12, fontweight='bold')
ax2.set_ylabel('Water Trapped at Position', fontsize=12, fontweight='bold')
ax2.set_title('Water Trapped per Position', fontsize=14, fontweight='bold')
ax2.grid(axis='y', alpha=0.3)

plt.tight_layout()
st.pyplot(fig)

st.markdown("---")

# Detailed results table
st.subheader("📊 Detailed Results")

results_data = []
for i, h in enumerate(heights):
    left_max = max(heights[:i+1]) if i >= 0 else 0
    right_max = max(heights[i:]) if i < len(heights) else 0
    water_at_i = max(0, min(left_max, right_max) - h)
    results_data.append({
        'Index': i,
        'Height': h,
        'Left Max': left_max,
        'Right Max': right_max,
        'Water Trapped': water_at_i
    })

df = pd.DataFrame(results_data)
st.dataframe(df, use_container_width=True)

st.markdown("---")

# Information section
st.subheader("ℹ️ How it Works")

with st.expander("Algorithm Explanation"):
    st.markdown("""
    ### Water Trapping Algorithm
    
    The algorithm calculates trapped water at each position:
    1. **Left Max**: Maximum height to the left (including current position)
    2. **Right Max**: Maximum height to the right (including current position)  
    3. **Water at Position**: min(left_max, right_max) - current_height
    
    **Example**: For heights [0,4,0,0,0,6,0,6,4,0]
    - At index 2: left_max=4, right_max=6, height=0
    - Water = min(4,6) - 0 = 4 units
    
    **Time Complexity**: O(n)
    **Space Complexity**: O(1)
    """)

with st.expander("About This Project"):
    st.markdown("""
    ### Water Tank Problem Solver
    
    This application solves the classic "Trapping Rain Water" problem using an optimized algorithm.
    
    **Features:**
    - ✅ Interactive input (text or sliders)
    - ✅ Real-time water calculation
    - ✅ Visual representation of blocks and water
    - ✅ Detailed breakdown per position
    - ✅ Beautiful data visualization
    
    **Technologies:**
    - Python 3.8+
    - Streamlit
    - Pandas
    - Matplotlib
    """)

st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>💻 Built with Streamlit | 🔧 Algorithm Optimization | 📊 Data Visualization</p>
    <p><a href='https://github.com/akashBv6680/WaterTankProblem'>View on GitHub</a></p>
</div>
""", unsafe_allow_html=True)
