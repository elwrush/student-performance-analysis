import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import os
import asyncio
from playwright.async_api import async_playwright
import json
from jinja2 import Environment, FileSystemLoader

# --- Load Configuration ---
with open('report_content.json', 'r', encoding='utf-8') as f:
    report_content = json.load(f)

# --- Parameters ---
ticker = "VNM"
initial_investment = 1000  # A nominal amount for calculation
ten_years_ago = datetime.now() - timedelta(days=10*365.25)
start_date_str = ten_years_ago.strftime("%Y-%m-%d")
end_date_str = datetime.now().strftime("%Y-%m-%d")
average_savings_rate = 0.02  # 2% average annual interest rate
projection_years = 10

# --- Step 1: Fetch ETF Data ---
try:
    data = yf.download(ticker, start=start_date_str, end=end_date_str)
    if data.empty:
        print(f"No data found for {ticker}.")
        exit()
    print(f"Successfully fetched data for {ticker}")
except Exception as e:
    print(f"Error fetching data for {ticker}: {e}")
    exit()

# --- Step 2: Calculate ETF Performance ---
all_dates = pd.date_range(start=start_date_str, end=end_date_str, freq='D')
etf_daily_values = pd.Series(0.0, index=all_dates)
savings_daily_values = pd.Series(0.0, index=all_dates)

first_valid_date = data.index[0]
initial_price = data.loc[first_valid_date, 'Close']
shares_bought = initial_investment / initial_price

reindexed_data = data.reindex(all_dates, method='ffill')
etf_daily_values = reindexed_data['Close'] * shares_bought
etf_daily_values = etf_daily_values.fillna(0)

current_value = etf_daily_values.iloc[-1]
appreciation = current_value - initial_investment

# --- Step 3: Calculate Savings Account Performance ---
current_savings_value = initial_investment
start_dt = datetime.strptime(start_date_str, "%Y-%m-%d")
for date in all_dates:
    if date >= start_dt:
        daily_rate = (1 + average_savings_rate)**(1/365) - 1
        current_savings_value *= (1 + daily_rate)
    savings_daily_values.loc[date] = current_savings_value

# --- Step 4: Generate Plot ---
plt.figure(figsize=(14, 7))
plt.plot(etf_daily_values.index, etf_daily_values.values, label=f'{ticker} Value', color='blue')
plt.plot(savings_daily_values.index, savings_daily_values.values, label='Savings Account Value', color='green')
plt.title(f'Investment Performance: {ticker} vs. Savings Account (10 Years)')
plt.xlabel('Date')
plt.ylabel('Value (Based on Initial $1000)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plot_filename = "investment_comparison.png"
plt.savefig(plot_filename)
print(f"Plot generated and saved to {plot_filename}")

# --- Step 5: Calculate Annualized Return for Projection ---
historical_years = (datetime.strptime(end_date_str, "%Y-%m-%d") - datetime.strptime(start_date_str, "%Y-%m-%d")).days / 365.25
annualized_etf_return = ((current_value / initial_investment)**(1/historical_years)) - 1

# --- Step 6: Prepare Content for HTML Template ---
stock_summaries_html_list = []
for fund_key, fund_info in report_content["stock_summaries"].items():
    stock_summaries_html_list.append(f"<h3>{fund_info.get('title', fund_key)}</h3>")
    stock_summaries_html_list.append(f"<ul>")
    stock_summaries_html_list.append(f"<li><strong>Purpose & Features:</strong> {fund_info.get('purpose_features', 'N/A')}</li>")
    stock_summaries_html_list.append(f"<li><strong>Vietnamese Equivalent:</strong> {fund_info.get('vietnamese_equivalent', 'N/A')}</li>")
    stock_summaries_html_list.append(f"<li><strong>Performance Highlight:</strong> {fund_info.get('performance', 'N/A')}</li>")
    stock_summaries_html_list.append(f"</ul>\n")
stock_summaries_html = "".join(stock_summaries_html_list)


# Projections
projected_etf_value_10yr = float(initial_investment * ((1 + annualized_etf_return) ** projection_years))
projected_etf_gain_10yr = float(projected_etf_value_10yr - initial_investment)
projected_savings_value_10yr = initial_investment * ((1 + average_savings_rate) ** projection_years)
projected_savings_gain_10yr = projected_savings_value_10yr - initial_investment

projection_details_html = f"""
<ul>
<li><strong>Projected ETF Portfolio Value (10 years):</strong> ${projected_etf_value_10yr:,.2f} (Based on an initial $1,000 investment)</li>
<li><strong>Projected ETF Portfolio Gain (10 years):</strong> ${projected_etf_gain_10yr:,.2f}</li>
<li><strong>Projected Savings Account Value (10 years):</strong> ${projected_savings_value_10yr:,.2f}</li>
<li><strong>Projected Savings Account Gain (10 years):</strong> ${projected_savings_gain_10yr:,.2f}</li>
</ul>
"""

# --- Step 7: Generate HTML Report ---
env = Environment(loader=FileSystemLoader('.'))
html_report_template = env.get_template("report_template.html")

context = {
    "report_headline": report_content["report_headline"],
    "greeting": report_content["greeting"],
    "intro_paragraph_1": report_content["intro_paragraph_1"],
    "intro_paragraph_2": report_content["intro_paragraph_2"],
    "portfolio_section_title": report_content["portfolio_section_title"],
    "portfolio_intro": report_content["portfolio_intro"],
    "stock_summaries_html": stock_summaries_html,
    "logic_section_title": report_content["logic_section_title"],
    "logic_content_html": report_content["logic_content_html"],
    "power_of_investing_title": report_content["power_of_investing_title"],
    "power_of_investing_intro": report_content["power_of_investing_intro"],
    "plot_image_path": plot_filename,
    "power_of_investing_conclusion": report_content["power_of_investing_conclusion"],
    "how_to_get_started_title": report_content["how_to_get_started_title"],
    "how_to_get_started_content_html": report_content["how_to_get_started_content_html"],
    "projection_title": report_content["projection_title"],
    "projection_intro": report_content["projection_intro"],
    "projection_details_html": projection_details_html,
    "projection_disclaimer": report_content["projection_disclaimer"],
    "conclusion_title": report_content["conclusion_title"],
    "conclusion_content": report_content["conclusion_content"],
    "methodology_title": report_content["methodology_title"],
    "methodology_content_html": report_content["methodology_content_html"]
}

html_output = html_report_template.render(context)
html_filename = "rianana_investment_advice.html"
with open(html_filename, "w", encoding="utf-8") as f:
    f.write(html_output)
print(f"HTML report generated and saved to {html_filename}")

# --- Step 8: Generate PDF Report ---
pdf_filename = "rianana_investment_advice.pdf"
async def generate_pdf():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(f"file:///{os.path.abspath(html_filename)}")
        await page.pdf(path=pdf_filename, format='A4', print_background=True, margin={'top': '1cm', 'right': '1cm', 'bottom': '1cm', 'left': '1cm'})
        await browser.close()
        print(f"PDF report generated and saved to {pdf_filename}")

asyncio.run(generate_pdf())
print(f"Report generated and saved to {html_filename} and {pdf_filename}")
