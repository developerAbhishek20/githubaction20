# lambda_function.py

def lambda_handler(event, context):
    print("testinf  V300")
    name = event.get("name", "User")

    return {
        "statusCode": 200,
        "message": f"Hello {name}"
    }