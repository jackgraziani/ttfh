# app.py

from flask import Flask, render_template, request
from fin_v2 import ticker_to_dict  # Import your renamed script

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    financial_data = None
    ticker_input = ""
    
    if request.method == 'POST':
        # Get the ticker from the HTML form
        ticker_input = request.form.get('ticker')
        
        if ticker_input:
            # Call your analysis function
            financial_data = ticker_to_dict(ticker_input.strip().upper())
            
    # Render the template, passing data if available
    return render_template(
        'index.html', 
        financial_data=financial_data, 
        ticker_input=ticker_input
    )

if __name__ == '__main__':
    # Use the internal Flask server for local testing
    app.run(debug=True)