# Stock Market Analysis Dashboard

A comprehensive web-based dashboard for analyzing stock market data, featuring interactive visualizations and correlation analysis for major tech companies (AAPL, GOOGL, MSFT, AMZN).

## Features

- **Interactive Price Trends**: Plotly-powered line charts showing stock price movements over time
- **Volume Analysis**: Bar charts displaying average trading volumes over selected periods
- **Market Capitalization**: Pie charts showing market share distribution
- **Correlation Heatmap**: Seaborn heatmap visualizing correlations between daily stock returns
- **D3.js Integration**: Standalone D3.js example for custom visualizations
- **Responsive Web Interface**: Flask-based dashboard with embedded charts

## Technologies Used

- **Backend**: Python Flask
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Matplotlib, Seaborn, D3.js
- **Frontend**: HTML, CSS, JavaScript

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/stock-market-analysis.git
   cd stock-market-analysis
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare data**:
   - Place your stock data CSV files in the project root
   - Ensure data format matches `cleaned_stock_data.csv` (columns: Date, Open, High, Low, Close, Adj_Close, Volume, Ticker)

## Usage

### Running the Dashboard

1. **Generate visualizations**:
   ```bash
   python dashboard_viz.py
   ```
   This creates chart files in the `outputs/` directory.

2. **Start the web server**:
   ```bash
   python app.py
   ```

3. **Access the dashboard**:
   Open your browser and navigate to `http://localhost:5000`

### Individual Components

- **dashboard_viz.py**: Generates all static and interactive charts
- **app.py**: Flask web application serving the dashboard
- **plot_stock.py**: Simple matplotlib/seaborn plotting example
- **d3_example.html**: Standalone D3.js visualization (accessible at `/d3`)

## Project Structure

```
stock-market-analysis/
│
├── app.py                      # Flask web application
├── dashboard_viz.py           # Chart generation script
├── plot_stock.py              # Simple plotting example
├── mathplotlib.py             # Additional matplotlib examples
├── d3_example.html            # D3.js visualization example
├── requirements.txt           # Python dependencies
├── cleaned_stock_data.csv     # Main stock data file
├── AMZN_stock_23-24.csv       # Amazon-specific data
│
├── templates/
│   └── index.html            # Dashboard HTML template
│
├── outputs/                  # Generated charts (auto-created)
│   ├── plotly_price_trends.html
│   ├── avg_volume_bar.png
│   ├── market_cap_pie.html
│   └── returns_correlation_heatmap.png
│
└── README.md                 # This file
```

## Data Format

The application expects CSV files with the following columns:
- `Date`: Trading date (YYYY-MM-DD format)
- `Open`: Opening price
- `High`: Daily high price
- `Low`: Daily low price
- `Close`: Closing price
- `Adj_Close`: Adjusted closing price
- `Volume`: Trading volume
- `Ticker`: Stock symbol (e.g., AAPL, GOOGL)

## Customization

### Adding New Tickers

1. Update `DESIRED_TICKERS` in `dashboard_viz.py`:
   ```python
   DESIRED_TICKERS = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]  # Add TSLA
   ```

2. Ensure corresponding data is available in your CSV files

### Modifying Date Ranges

Adjust date filtering in `dashboard_viz.py`:
```python
# For volume bar chart (currently last 90 days)
start_date = max_date - pd.Timedelta(days=90)

# For correlation heatmap (currently full dataset)
# Add filtering if needed
```

### Updating Market Cap Data

Modify static market caps in `get_latest_market_caps()` function or add MarketCap column to your data.

## Dependencies

Key packages (see `requirements.txt` for full list):
- Flask==2.3.3
- pandas==2.0.3
- numpy==1.24.3
- plotly==5.15.0
- matplotlib==3.7.2
- seaborn==0.12.2

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Screenshots

*Add screenshots of your dashboard here when available*

## Acknowledgments

- Data sources: Various stock market APIs and historical data providers
- Visualization libraries: Plotly, Matplotlib, Seaborn, D3.js
- Web framework: Flask

## Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/stock-market-analysis/issues) page
2. Create a new issue with detailed information
3. Contact the maintainers

---

**Note**: This project is for educational and analytical purposes. Always verify data accuracy and consult financial professionals for investment decisions.
