# WaterTankProblem
Web application to solve the Water Tank Problem - Calculate units of water trapped between blocks using HTML/CSS/JS and Python Streamlit. Features interactive visualization with SVG graphics and both web and Python interfaces.


## 🎯 Live Demo

### 🌐 Try on Streamlit Cloud
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://watertankproblem-ldkufrjegqdt3dmk4ym23f.streamlit.app/)

**Quick Links:**
- 🚀 **Streamlit App:** [watertankproblem-ldkufrjegqdt3dmk4ym23f.streamlit.app](https://watertankproblem-ldkufrjegqdt3dmk4ym23f.streamlit.app/)
- 🌐 **Web App:** [akashbv6680.github.io/WaterTankProblem](https://akashbv6680.github.io/WaterTankProblem/)
- 📄 **GitHub:** [github.com/akashBv6680/WaterTankProblem](https://github.com/akashBv6680/WaterTankProblem)


## 📋 Problem Statement

Given an array `heights` representing the heights of blocks, calculate the total units of water that can be trapped between the blocks after raining.

**Constraints:**
- n > -1 (array always contains valid block heights)
- Heights are non-negative integers

**Example:**
```
Input:  [0, 4, 0, 0, 0, 6, 0, 6, 4, 0]
Output: 18 units
```

The water gets trapped between the blocks based on their heights.

## ✨ Features

✅ **Interactive Visualization** - Real-time SVG visualization of blocks and trapped water
✅ **Multiple Input Methods** - Text input (comma-separated) or individual sliders
✅ **Detailed Analysis** - Step-by-step breakdown of water trapped at each position
✅ **Algorithm Visualization** - Matplotlib charts showing water distribution
✅ **Dual Interface** - Both HTML/JS web app and Python Streamlit app
✅ **Test Cases** - Pre-loaded example test cases
✅ **Responsive Design** - Works on desktop and mobile devices
✅ **Algorithm Explanation** - Learn how the solution works

## 🛠️ Tech Stack

### Frontend (Web Application)
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with gradients and animations
- **JavaScript (Vanilla)** - Dynamic DOM manipulation and SVG rendering
- **SVG** - Vector graphics for block and water visualization

### Backend (Streamlit App)
- **Python** - Core logic
- **Streamlit** - Interactive web framework
- **Pandas** - Data manipulation and display
- **Matplotlib** - Data visualization
- **NumPy** - Numerical computations

## 📁 Files

```
WaterTankProblem/
├── index.html          # Main HTML web application
├── app.py              # Streamlit Python application
├── requirements.txt    # Python dependencies
└── README.md          # Project documentation
```

## 🧮 How It Works

### Algorithm Explanation

The solution uses the **Two-Pass Left-Right Approach**:

1. **Preprocessing:**
   - For each position, calculate the maximum height to its left
   - For each position, calculate the maximum height to its right

2. **Water Calculation:**
   - Water at position i = min(left_max, right_max) - height[i]
   - If the result is negative, no water can be trapped at that position

3. **Total Water** = Sum of water trapped at all positions

### Complexity Analysis

**Time Complexity:** O(n)
- Single pass to calculate left_max and right_max arrays
- Single pass to calculate water trapped

**Space Complexity:** O(n)
- Arrays to store left_max and right_max values
- No additional recursive call stack

## 🚀 Deployment

### Streamlit Cloud
The app is automatically deployed to [Streamlit Cloud](https://watertankproblem-ldkufrjegqdt3dmk4ym23f.streamlit.app/) whenever code is pushed to the `main` branch.

**Deployment Configuration:**
- Repository: `akashBv6680/WaterTankProblem`
- Branch: `main`
- Main file: `app.py`

### GitHub Pages (Web App)
To enable GitHub Pages deployment:
1. Go to repository settings
2. Navigate to Pages section
3. Select `main` branch as source
4. Access the live app at: `https://akashbv6680.github.io/WaterTankProblem/`

## 📚 Learning Resources

- [LeetCode - Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/)
- [GeeksforGeeks - Trapping Rain Water](https://www.geeksforgeeks.org/trapping-rain-water/)
- [Algorithm Visualizer](https://algorithm-visualizer.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [MDN Web Docs - SVG](https://developer.mozilla.org/en-US/docs/Web/SVG)

## 🎓 Test Cases

| Input | Expected Output | Description |
|-------|-----------------|-------------|
| `0,4,0,0,0,6,0,6,4,0` | 18 units | Standard example with multiple peaks |
| `0,1,0,2,1,0,1,4,6` | 6 units | Mixed height configuration |
| `2,0,2` | 2 units | Simple valley |
| `1,1,1` | 0 units | Flat blocks (no water trapped) |
| `0` | 0 units | Single block |

## 🎯 Use Cases & Applications

- **Rain Water Harvesting** - Calculating water collection in terrain
- **Reservoir Design** - Determining storage capacity
- **Flood Management** - Understanding water flow patterns
- **Interview Preparation** - Classic coding interview problem
- **Algorithm Study** - Learning dynamic programming and two-pointer techniques

## 📝 Contributing Guidelines

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes and test thoroughly
4. Commit with clear messages: `git commit -m 'Add: feature description'`
5. Push to your branch: `git push origin feature/your-feature`
6. Submit a Pull Request with detailed description

## ❔ Frequently Asked Questions (FAQ)

**Q: How do I use the web application?**
A: Enter block heights as comma-separated values (e.g., `0,4,0,0,0,6,0,6,4,0`) and click the Calculate button. The visualization will show the trapped water in blue.

**Q: Can I modify individual block heights?**
A: Yes! In the Streamlit app, select "Individual Sliders" input method to adjust each block height using sliders.

**Q: What's the maximum number of blocks?**
A: The web app handles arrays of any reasonable size. The Streamlit app limits to 20 blocks for UI clarity, but this can be modified.

**Q: Can I deploy this myself?**
A: Yes! Fork the repository and deploy to your own Streamlit Cloud account. See the Deployment section for instructions.

**Q: Is there a time limit for calculations?**
A: No, the algorithm runs in O(n) time, so calculations are instantaneous even for large arrays.

## 👤 Author

**Akash B V**
- GitHub: [@akashBv6680](https://github.com/akashBv6680)
- Project: [WaterTankProblem](https://github.com/akashBv6680/WaterTankProblem)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

**Made with ❤️ for learning and interview preparation**
