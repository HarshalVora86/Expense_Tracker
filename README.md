<div align="center">

# 💸 Smart Expense Tracker

### *Take control of your finances — one rupee at a time.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge&logo=plotly&logoColor=white)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-4C72B0?style=for-the-badge)](https://seaborn.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![CSV](https://img.shields.io/badge/Storage-CSV%20File-brightgreen?style=for-the-badge&logo=files&logoColor=white)]()
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

<br/>

> A **Python-based CLI expense tracker** with persistent CSV storage, statistical summaries, category filtering, and a rich 4-panel financial report — built for anyone who wants data-driven insight into their spending habits.

<br/>

---

</div>

## 📸 Screenshots

<table>
  <tr>
    <td align="center"><b>➕ Adding an Expense</b></td>
    <td align="center"><b>📊 Expense Summary</b></td>
  </tr>
  <tr>
    <td><img src="assets/screenshots/s1.png" width="420"/></td>
    <td><img src="assets/screenshots/s2.png" width="420"/></td>
  </tr>
  <tr>
    <td align="center"><b>🔍 Filtering by Category</b></td>
    <td align="center"><b>📈 Financial Report</b></td>
  </tr>
  <tr>
    <td><img src="assets/screenshots/s3.png" width="420"/></td>
    <td><img src="assets/screenshots/s4.png" width="420"/></td>
  </tr>
</table>

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ **Add Expense** | Log expenses with date, amount, category & description |
| 📊 **Summary Stats** | View total, mean, median, min, max & category-wise breakdown |
| 🔍 **Filter by Category** | Instantly filter records by Food, Transport, Utilities or Entertainment |
| 📈 **Visual Report** | Auto-generates a 4-panel chart: bar, line, pie & histogram |
| 💾 **Persistent Storage** | All data is saved to a local CSV file — no database needed |
| ✅ **Input Validation** | Date format checks, positive-amount enforcement, and valid category guard |

---

## 🧠 How It Works — Application Flow

```mermaid
flowchart TD
    A([🚀 Start Application]) --> B[Load expenses.csv]
    B --> C{File Exists?}
    C -- No --> D[Create Empty DataFrame]
    C -- Yes --> E[Parse & Clean Data]
    D --> F
    E --> F[📋 Display Main Menu]

    F --> G{User Choice}

    G -- 1 --> H[➕ Add Expense]
    H --> H1{Valid Input?}
    H1 -- ❌ No --> H2[Show Error Message]
    H2 --> F
    H1 -- ✅ Yes --> H3[Append to DataFrame]
    H3 --> H4[Save to CSV]
    H4 --> F

    G -- 2 --> I[📊 View Summary]
    I --> I1[Calculate Stats via NumPy]
    I1 --> I2[Category-wise Totals]
    I2 --> I3[Monthly Averages]
    I3 --> F

    G -- 3 --> J[🔍 Filter Expenses]
    J --> J1[Match Category in DataFrame]
    J1 --> J2[Print Filtered Table]
    J2 --> F

    G -- 4 --> K[📈 Generate Report]
    K --> K1[Bar Chart — Category Totals]
    K --> K2[Line Chart — Spending Over Time]
    K --> K3[Pie Chart — Distribution]
    K --> K4[Histogram — Amount Spread]
    K1 & K2 & K3 & K4 --> K5[Save as expense_report.png]
    K5 --> F

    G -- 5 --> L([👋 Exit])

    style A fill:#4CAF50,color:#fff
    style L fill:#f44336,color:#fff
    style H1 fill:#FF9800,color:#fff
    style G fill:#2196F3,color:#fff
```

---

## 🗂️ Project Structure

```
📦 Expense_Tracker/
├── 📄 expense_tracker.py      # Main application — all logic lives here
├── 📊 expenses.csv            # Persistent data storage (auto-created/updated)
├── 🖼️ expense_report.png      # Generated financial report (created on demand)
├── 📁 assets/
│   └── 📁 screenshots/
│       ├── s1.png             # Add expense screenshot
│       ├── s2.png             # Summary screenshot
│       ├── s3.png             # Filter screenshot
│       └── s4.png             # Report screenshot
└── 📘 README.md
```

---

## 🛠️ Tech Stack

| Library | Role |
|---|---|
| 🐼 **Pandas** | DataFrame management, CSV I/O, groupby analysis |
| 🔢 **NumPy** | Statistical calculations (sum, mean, median, min, max) |
| 📉 **Matplotlib** | Bar, line, and pie chart rendering |
| 🎨 **Seaborn** | Styled histogram with category hue |
| 🐍 **Python `datetime`** | Date parsing and format validation |

---

## ⚙️ Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/HarshalVara86/Expense_Tracker.git
cd Expense_Tracker
```

**2. Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn
```

**3. Run the application**
```bash
python expense_tracker.py
```

> 💡 **Note:** If `expenses.csv` does not exist in the directory, make sure to create it with headers: `Date,Amount,Category,Description`

---

## 🚀 Usage Guide

Once the app is running, you'll see the interactive menu:

```
=========================
1. Add expense
2. View summary
3. Filter expenses
4. Generate report
5. Exit
```

### ➕ Adding an Expense
```
Enter date (YYYY-MM-DD): 2026-03-06
Enter amount: 250
Enter category: Food
Enter description: Lunch at food court
✅ Expense added: Food - Rs.250.0 on 2026-03-06
```

### 📊 Valid Categories
| Category | Icon |
|---|---|
| Food | 🍔 |
| Transport | 🚌 |
| Utilities | 💡 |
| Entertainment | 🎬 |

---

## 📊 Sample Financial Report

The **Generate Report** option produces a `expense_report.png` with 4 panels:

- 📊 **Bar Chart** — Total spend per category
- 📈 **Line Chart** — Spending trend over time
- 🥧 **Pie Chart** — Percentage distribution by category
- 📉 **Histogram** — Frequency of expense amounts, colour-coded by category

---

## 🔮 Future Enhancements

- [ ] 🌐 Web-based dashboard (Flask / Streamlit)
- [ ] 📅 Monthly budget limits with alerts
- [ ] 🏷️ Custom user-defined categories
- [ ] 📤 Export reports to PDF
- [ ] 🗄️ SQLite database backend for scalability

---

## 👤 Author

**Harshal Vora**

[![GitHub](https://img.shields.io/badge/GitHub-HarshalVara86-181717?style=for-the-badge&logo=github)](https://github.com/HarshalVara86)

---

<div align="center">

⭐ **If you found this project useful, consider giving it a star!** ⭐

*Made with ❤️ and Python*

</div>
