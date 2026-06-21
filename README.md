<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Financial Operations & Executive Revenue Intelligence Platform</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-900 text-gray-100 font-sans">

    <header class="border-b border-gray-800 bg-gray-950 px-6 py-4 flex justify-between items-center">
        <div>
            <h1 class="text-xl font-bold tracking-tight text-emerald-400">FIN-OPS INTELLIGENCE</h1>
            <p class="text-xs text-gray-400">Corporate Revenue Forecasting & Risk Stratification Pipeline</p>
        </div>
        <div class="bg-emerald-950/50 border border-emerald-500/30 text-emerald-400 px-3 py-1 rounded text-xs font-mono">
            Status: Production Ready
        </div>
    </header>

    <main class="max-w-7xl mx-auto p-6 space-y-6">

        <section class="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div class="bg-gray-950 border border-gray-800 p-4 rounded-xl">
                <p class="text-xs font-medium text-gray-400 uppercase tracking-wider">Gross Run Rate (MRR)</p>
                <p class="text-2xl font-bold mt-1 text-white">$456,000</p>
                <span class="text-xs text-emerald-400 font-medium">↑ 14.2% QoQ Trend</span>
            </div>
            <div class="bg-gray-950 border border-gray-800 p-4 rounded-xl">
                <p class="text-xs font-medium text-gray-400 uppercase tracking-wider">Active Account Core</p>
                <p class="text-2xl font-bold mt-1 text-white">1,000</p>
                <span class="text-xs text-gray-400">Enterprise & SME Contract Base</span>
            </div>
            <div class="bg-gray-950 border border-gray-800 p-4 rounded-xl">
                <p class="text-xs font-medium text-gray-400 uppercase tracking-wider">ML-Forecasted Run (Next 12M)</p>
                <p class="text-2xl font-bold mt-1 text-emerald-400">$312,500</p>
                <span class="text-xs text-gray-400">Optimized ARIMA Path Matrix</span>
            </div>
            <div class="bg-gray-950 border border-gray-800 p-4 rounded-xl">
                <p class="text-xs font-medium text-gray-400 uppercase tracking-wider">Churn Risk Profile</p>
                <p class="text-2xl font-bold mt-1 text-rose-400">18.0%</p>
                <span class="text-xs text-rose-500 font-medium">Target: Active Interventions</span>
            </div>
        </section>

        <section class="bg-gray-950 border border-gray-800 p-4 rounded-xl flex items-center space-x-4">
            <span class="text-sm font-semibold text-gray-300">📊 Filter Dashboard View:</span>
            <button onclick="updateDashboardView('all')" id="btn-all" class="px-4 py-1.5 rounded-lg text-xs font-medium bg-emerald-500 text-gray-950 transition">Consolidated View</button>
            <button onclick="updateDashboardView('enterprise')" id="btn-enterprise" class="px-4 py-1.5 rounded-lg text-xs font-medium bg-gray-800 text-gray-300 hover:bg-gray-700 transition">Enterprise Tier Only</button>
        </section>

        <section class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div class="bg-gray-950 border border-gray-800 p-5 rounded-xl">
                <h3 class="text-sm font-bold text-gray-200 mb-4 uppercase tracking-wide">12-Month Advanced Revenue Forecast Trajectory</h3>
                <div class="h-64 relative">
                    <canvas id="revenueForecastChart"></canvas>
                </div>
            </div>

            <div class="bg-gray-950 border border-gray-800 p-5 rounded-xl">
                <h3 class="text-sm font-bold text-gray-200 mb-4 uppercase tracking-wide">ML Root-Cause Churn Feature Weights</h3>
                <div class="h-64 relative">
                    <canvas id="churnFeatureChart"></canvas>
                </div>
            </div>
        </section>

    </main>

    <script>
        // Core Datasets
        const originalForecastData = [185000, 198000, 194000, 220000, 206000, 203000, 213000, 209000, 219000, 228000, 234000, 242000];
        const enterpriseForecastData = [85000, 92000, 91000, 110000, 99000, 96000, 105000, 101000, 112000, 115000, 120000, 128000];
        const timelineLabels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

        // Initialize Forecast Line Chart
        const ctxForecast = document.getElementById('revenueForecastChart').getContext('2d');
        const revenueChart = new Chart(ctxForecast, {
            type: 'line',
            data: {
                labels: timelineLabels,
                datasets: [{
                    label: 'ARIMA Modeled Baseline ($)',
                    data: originalForecastData,
                    borderColor: '#10b981',
                    backgroundColor: 'rgba(16, 185, 129, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.3
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    x: { grid: { color: '#1f2937' }, ticks: { color: '#9ca3af' } },
                    y: { grid: { color: '#1f2937' }, ticks: { color: '#9ca3af' } }
                }
            }
        });

        // Initialize Churn Feature Weight Bar Chart
        const ctxChurn = document.getElementById('churnFeatureChart').getContext('2d');
        const churnChart = new Chart(ctxChurn, {
            type: 'bar',
            data: {
                labels: ['NPS Score', 'Support Tickets', 'Usage Score', 'MRR Core', 'Contract Length'],
                datasets: [{
                    data: [0.38, 0.29, 0.18, 0.10, 0.05],
                    backgroundColor: ['#f43f5e', '#fb7185', '#fda4af', '#fecdd3', '#ffe4e6'],
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    x: { grid: { display: false }, ticks: { color: '#9ca3af' } },
                    y: { grid: { color: '#1f2937' }, ticks: { color: '#9ca3af' } }
                }
            }
        });

        // Interactive Filter Script Logic
        function updateDashboardView(tier) {
            const btnAll = document.getElementById('btn-all');
            const btnEnt = document.getElementById('btn-enterprise');

            if (tier === 'all') {
                revenueChart.data.datasets[0].data = originalForecastData;
                revenueChart.data.datasets[0].label = 'Consolidated Modeled Baseline ($)';
                btnAll.className = "px-4 py-1.5 rounded-lg text-xs font-medium bg-emerald-500 text-gray-950 transition";
                btnEnt.className = "px-4 py-1.5 rounded-lg text-xs font-medium bg-gray-800 text-gray-300 hover:bg-gray-700 transition";
            } else {
                revenueChart.data.datasets[0].data = enterpriseForecastData;
                revenueChart.data.datasets[0].label = 'Enterprise Contract Stream Only ($)';
                btnAll.className = "px-4 py-1.5 rounded-lg text-xs font-medium bg-gray-800 text-gray-300 hover:bg-gray-700 transition";
                btnEnt.className = "px-4 py-1.5 rounded-lg text-xs font-medium bg-emerald-500 text-gray-950 transition";
            }
            revenueChart.update();
        }
    </script>
</body>
</html>

# Financial Operations Analytics & Revenue Intelligence Platform

[cite_start]An end-to-end financial operations data pipeline and machine learning platform built to evaluate recurring revenue streams, mitigate contractual revenue leakage, and optimize subscriber profitability portfolios[cite: 1, 2]. 

[cite_start]This project bridges the gap between raw ledger transactions and strategic corporate planning by engineering data structures and deploying predictive analytics models[cite: 52, 139].

---

## 🚀 Key Analytical Engines

### 1. Advanced Revenue Forecasting (Time-Series)
* [cite_start]**Objective:** Predict future monthly corporate earnings using historical baseline performance data to support mid-to-long-term strategic financial budgeting[cite: 52, 139, 156].
* [cite_start]**Methodology:** Implemented and backtested a statistical **ARIMA (Autoregressive Integrated Moving Average)** model to forecast a continuous 12-month future revenue trajectory while actively tracking operational seasonal surges[cite: 93, 211, 234].

### 2. Churn Risk Stratification (Machine Learning)
* [cite_start]**Objective:** Identify high-risk subscriber accounts proactively before contract termination to drive targeted customer success interventions[cite: 142, 144, 168].
* [cite_start]**Methodology:** Developed a **Random Forest Classifier** to evaluate multidimensional behavioral indicators (such as product usage velocity, support ticket spikes, and Net Promoter Scores) to isolate and rank core risk feature weights driving customer attrition[cite: 22, 180, 223].

### 3. Customer Portfolio Segmentation (Unsupervised Learning)
* [cite_start]**Objective:** Classify the multi-tiered subscriber base into distinct, actionable cohorts to optimize enterprise resource allocation and maximize ROI[cite: 150, 151].
* [cite_start]**Methodology:** Executed an unsupervised **K-Means Clustering** algorithm built on standardized Monthly Recurring Revenue (MRR) tiers and interactive account activity dimensions to automatically separate stable revenue streams from at-risk portfolios[cite: 219, 225, 241].

### 4. Executive Interactive Dashboard
* [cite_start]**Objective:** Translate complex time-series trajectories and risk tables into a clean front-end application built for corporate stakeholders[cite: 244, 278].
* **Methodology:** Designed a single-page interactive web interface utilizing **HTML5, Tailwind CSS, and Chart.js**, featuring live client-side JavaScript calculation filters to dynamically isolate performance views (e.g., Consolidated vs. Enterprise-only views).

---

## 📁 Repository Directory Structure

```text
financial-operations-analytics/
│
├── data/
│   ├── raw/                  # Raw simulated historical transaction ledgers & customer profiles
│   │   ├── financial_customers.csv
│   │   └── monthly_revenue.csv
│   └── processed/            # Feature-engineered outputs and K-Means cluster maps
│       └── rfm_segmentation.csv
│
├── financial_viz/            # High-resolution visual charts exported from the notebooks
│   ├── revenue_forecast_comparison.png
│   └── churn_feature_importance.png
│
├── notebooks/                # Documented production scripts handling EDA and ML models
│   ├── 01_Data_Acquisition_and_Exploration.ipynb
│   ├── 02_Revenue_Forecasting.ipynb
│   └── 03_Churn_Prediction.ipynb
│
├── dashboards/               # Live interactive web application asset
│   └── index.html
│
└── README.md                 # Project executive summary and overview

#Author - Jitender Tehilyani
