from lambda_function import lambda_handler


def test_lambda_handler():
    event = {
        "name": "Ashok"
    }

    response = lambda_handler(event, None)

    assert response["statusCode"] == 200
    assert response["message"] == "Hello Ashok"


def test_lambda_handler_without_name():
    response = lambda_handler({}, None)

    assert response["statusCode"] == 200
    assert response["message"] == "Hello User"