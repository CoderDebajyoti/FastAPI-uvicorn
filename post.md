# post example
curl.exe -X POST -H "Content-Type: application/json" "http://127.0.0.1:8000/items?item=banana"

That line sends a **POST request** to the FastAPI endpoint `/items` running locally.
It uses Windows `curl.exe`, sets the `Content-Type` to JSON, and passes `item=banana` as a query parameter, which the server adds to the `items` list and returns in the response.