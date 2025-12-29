import requests
import json
from tabulate import tabulate
def define_Api_interface():
    print("\n--- Defining API Interface ---")
    api_url ="https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=bfdd91b5d2c9165109219c8b7fc76585"
    supported_methods = ["GET"]
    print(f"API Endpoint: {api_url}")
    print(f"Supported Methods: {supported_methods}")
def remote_api_example():
    print("\n--- Remote API Example ---")
    url_age = "https://api.agify.io?name=Lakshmipriya"
    try:
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()
        print("Agify API Response (Predict Age):")
        print(tabulate(data.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching Agify API:", e)
    #example2
    url_crypto = "https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-29kLgfR5XShfoXADbJPAyYaA"
    try:
        response = requests.get(url_crypto)
        response.raise_for_status()
        crypto_data = response.json()
        print("\nCoinGecko API Response (Bitcoin Price USD):")
        print(tabulate(crypto_data['bitcoin'].items(), headers=["Currency", "Price"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching CoinGecko API:", e)
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()
        print(f"\nCovid-19 Global Cases: {covid_data['cases']:,}, Deaths: {covid_data['deaths']:,}")
    except requests.exceptions.RequestException as e:
        print("Error fetching Covid-19 API:", e)
def api_from_command_line():
    print("\n--- API from command Line Example ---")
    try:
        post_id = input("Enter a post ID (1-100):")
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url)
        response.raise_for_status()
        post = response.json()
        print("\nPost Details:")
        print(tabulate(post.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching post data:", e)
    except ValueError:
        print("Invalid input. Please enter a numeric post ID.")
def api_limits_example():
    print("\n--- API Limits Example ---")
    max_requests_per_minute = 5
    current_requests = 3
    print(f"Max requests allowed per minute: {max_requests_per_minute}")
    if current_requests < max_requests_per_minute:
        print("You can make more requests")
    else:
        print("Request limit reached. Please wait.")  
#API JAVASCRIPT SPA
def api_for_js_spa():
    print("\n ---API in javascript SPA---")
    example_js_code ="""
fetch('https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-29kLgfR5XShfoXADbJPAyYaA"')
    .then(response =>response.json())
    .then(data=>console.log('Bitcoin price USD:',data))
    .catch(error=>console.error(error));
    """ 
    print("example JS code to fetch API data in SPA:\n", example_js_code)
def api_on_action_js_spa():
    print("\n--- API on Action: javascript SPA Demo ---")    
    html_content = """      
<!DOCTYPE html>
<html>
<head>
    <title>SPA API Demo</title>
</head>
<body>
    <h2>Bitcoin price in USD(via API)</h2>
    <div id="price"Loading...</div> 
    <script>
    fetch('https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG29kLgfR5XShfoXADbJPAyYaA')
        .then(response=> response.json())
        .then(data=>{
            document.getElementById('price').innerText ='Bitcoin price USD:'+data.bitcoin.usd;
        }) 
        .catch(error=>{
            document.getElementById('price').innerText ='Error fetching data';
            console.error(error);
        });
    </script> 
</body>
</html>
"""
 #save HTML file
    file_name="spa_api_demo.html"
    with open(file_name,"w")as f:
        f.write(html_content)
    print(f"SPA demo HTML file created: {file_name}")
    print("Open this file in a browser to see live API data in action.")    
if __name__== " __main__":
    print("\n =====ENHANCED REAL -TIME API INTEGRATION IN PYTHON DEMO=====")
    define_Api_interface()
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()
    print("\n===== DEMO COMPLETED =====\n")

           