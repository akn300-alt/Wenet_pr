
from pysimplesoap.client import SoapClient


# Connect through Nginx instead of the Python server
client = SoapClient(
    wsdl="http://127.0.0.1:83/?wsdl",
    trace=True
)


# Send three geographic points
response = client.CalculateTriangle(

    lon1=51.3890,
    lat1=35.6892,

    lon2=51.4000,
    lat2=35.7000,

    lon3=51.4100,
    lat3=35.6800

)


# Check the calculation result
if response["success"]:

    print("Triangle calculated successfully.")

    print("Side AB:", response["side_ab"])

    print("Side BC:", response["side_bc"])

    print("Side CA:", response["side_ca"])

    print("Perimeter:", response["perimeter"])

    print("Area:", response["area"])

else:

    print("Calculation failed.")

    print("Error:", response["message"])
