from fastapi import Request
from fastapi.responses import Response

@app.api_route("/data", methods=["GET", "HEAD"])
def get_data(request: Request):
    if request.method == "HEAD":
        # Return headers with no body
        # You can also add content-length or other headers if needed
        return Response()
    try:
        with open("data.csv", mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data = list(reader)
        return JSONResponse(content=data)
    except FileNotFoundError:
        return JSONResponse(status_code=404, content={"error": "CSV file not found"})
