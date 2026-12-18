
from pysimplesoap.server import SoapDispatcher, SOAPHandler

from http.server import HTTPServer

from urllib.parse import urlparse, parse_qs

from triangle_calculation import calculate_triangle


# Create the SOAP Dispatcher
dispatcher = SoapDispatcher(
    name="TriangleService",
    location="http://127.0.0.1:8000/",
    action="http://127.0.0.1:8000/",
    namespace="http://example.com/triangle.wsdl",
    trace=True,
    ns=True
)


# Define the main SOAP service function
def CalculateTriangle(
    lon1, lat1,
    lon2, lat2,
    lon3, lat3
):

    try:

        result = calculate_triangle(
            lon1, lat1,
            lon2, lat2,
            lon3, lat3
        )

        return {
            "side_ab": float(result["side_ab"]),
            "side_bc": float(result["side_bc"]),
            "side_ca": float(result["side_ca"]),
            "perimeter": float(result["perimeter"]),
            "area": float(result["area"]),
            "success": True,
            "message": "Triangle calculated successfully."
        }

    except (ValueError, TypeError) as error:

        return {
            "side_ab": 0.0,
            "side_bc": 0.0,
            "side_ca": 0.0,
            "perimeter": 0.0,
            "area": 0.0,
            "success": False,
            "message": str(error)
        }


# Register the function in the SOAP Dispatcher
dispatcher.register_function(
    name="CalculateTriangle",

    fn=CalculateTriangle,

    returns={
        "side_ab": float,
        "side_bc": float,
        "side_ca": float,
        "perimeter": float,
        "area": float,
        "success": bool,
        "message": str
    },

    args={
        "lon1": float,
        "lat1": float,
        "lon2": float,
        "lat2": float,
        "lon3": float,
        "lat3": float
    }
)


# Define the SOAP request handler
class TriangleSOAPHandler(SOAPHandler):

    def do_GET(self):

        parsed_path = urlparse(self.path)

        path = parsed_path.path.strip('/')

        query_params = parse_qs(parsed_path.query)

        if path == "" and (
            "wsdl" in query_params or not query_params
        ):

            wsdl_xml = dispatcher.wsdl()

            if isinstance(wsdl_xml, str):
                wsdl_xml = wsdl_xml.encode("utf-8")

            self.send_response(200)

            self.send_header(
                "Content-Type",
                "text/xml; charset=utf-8"
            )

            self.send_header(
                "Content-Length",
                str(len(wsdl_xml))
            )

            self.end_headers()

            self.wfile.write(wsdl_xml)

            return

        self.send_error(404, "Page not found")

    def do_POST(self):

        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        if content_length <= 0:
            self.send_error(400, "Empty request")
            return

        data_bytes = self.rfile.read(content_length)

        data = data_bytes.decode("utf-8")

        fault = {}

        response = self.server.dispatcher.dispatch(
            data,
            fault=fault
        )

        if isinstance(response, str):
            response = response.encode("utf-8")

        if fault:
            self.send_response(500)
        else:
            self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/xml; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(response))
        )

        self.end_headers()

        self.wfile.write(response)


# Run the HTTP server
if __name__ == "__main__":

    httpd = HTTPServer(
        ("127.0.0.1", 8000),
        TriangleSOAPHandler
    )

    httpd.dispatcher = dispatcher

    print("Triangle SOAP Service is running...")

    print("Service URL: http://127.0.0.1:8000/")

    print("WSDL URL: http://127.0.0.1:8000/?wsdl")

    httpd.serve_forever()
