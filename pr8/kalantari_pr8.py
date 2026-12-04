
# Ali Kalantari - (810305058) - Pr8 - Wenet



# Import Tkinter to create the graphical user interface (GUI).
import tkinter as tk

# Import additional Tkinter modules for widgets, file selection, and message boxes.
from tkinter import ttk, filedialog, messagebox

# Import ElementTree to read and parse the XML structure of KML files.
import xml.etree.ElementTree as ET

# Import the math module for mathematical operations used in distance calculations.
import math


# Define the Earth's mean radius in kilometers for the Haversine distance calculation.
EARTH_RADIUS = 6371.0088

# Define the XML namespace used in KML files to locate their elements correctly.
KML_NAMESPACE = {"k": "http://www.opengis.net/kml/2.2"}


def read_pharmacies(file_path):
    """Read pharmacy names and coordinates from a KML file."""

    # Parse the KML file and get its root XML element.
    root = ET.parse(file_path).getroot()

    # Create an empty list to store the extracted pharmacy information.
    pharmacies = []

    # Find all Placemark elements in the KML file.
    # Each Placemark represents a geographical feature, such as a pharmacy.
    for placemark in root.findall(".//k:Placemark", KML_NAMESPACE):

        # Extract the pharmacy name from the Placemark.
        # If no name exists, use an empty string as the default value.
        # strip() removes any unnecessary whitespace from the beginning and end.
        name = placemark.findtext(
            "k:name", default="", namespaces=KML_NAMESPACE
        ).strip()

        # Find the coordinates element inside the Point element.
        coordinates = placemark.find(
            ".//k:Point/k:coordinates", KML_NAMESPACE
        )

        # Skip this Placemark if its coordinates are missing or empty.
        if coordinates is None or not coordinates.text:
            continue

        # Remove unnecessary whitespace and separate the coordinate values.
        # KML stores Point coordinates in the order: longitude, latitude, altitude.
        values = coordinates.text.strip().split(",")

        # Convert the first two coordinate values from strings to floating-point numbers.
        # The altitude value, if present, is not needed in this program.
        longitude, latitude = map(float, values[:2])

        # Add the pharmacy information to the list as a dictionary.
        # Use a default name if the pharmacy name is missing.
        pharmacies.append({
            "name": name or "نام ثبت نشده",
            "latitude": latitude,
            "longitude": longitude
        })

    # Check whether at least one valid pharmacy point was extracted from the file.
    if not pharmacies:
        raise ValueError("No valid pharmacy points found in the KML file.")

    # Return the list containing all extracted pharmacy information.
    return pharmacies


def haversine(lat1, lon1, lat2, lon2):
    """Calculate the great-circle distance between two points."""

    # Convert all four coordinate values from degrees to radians.
    # Trigonometric functions in the math module work with radians.
    lat1, lon1, lat2, lon2 = map(
        math.radians, [lat1, lon1, lat2, lon2]
    )

    # Calculate the difference between the two latitudes and longitudes.
    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    # Calculate the Haversine intermediate value (a).
    # This value is used to determine the central angle between the two points.
    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    # Keep the value of a within the valid range [0, 1].
    # This prevents possible floating-point rounding errors from causing
    # invalid values in the following square root calculations.
    a = min(1.0, max(0.0, a))

    # Calculate the central angle (c) between the two points in radians.
    # atan2 provides a numerically robust way to calculate this angle.
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    # Multiply the central angle by the Earth's mean radius.
    # The resulting distance is expressed in kilometers.
    return EARTH_RADIUS * c


def find_nearest_pharmacy(pharmacies, latitude, longitude):
    """Find the nearest pharmacy to the user's location."""

    # Use min() to find the pharmacy with the smallest distance
    # from the user's coordinates.
    # The key argument calculates the distance for each pharmacy
    # using the Haversine function.
    return min(
        pharmacies,
        key=lambda pharmacy: haversine(
            latitude,
            longitude,
            pharmacy["latitude"],
            pharmacy["longitude"]
        )
    )


# Define the main application class.
# This class manages the graphical interface and user interactions.
class PharmacyApp:

    # Initialize the application and configure its main window.
    def __init__(self, root):

        # Store the main Tkinter window as an instance attribute.
        self.root = root

        # Set the title displayed at the top of the application window.
        self.root.title("Nearest Pharmacy Finder")

        # Set the window dimensions to 500 pixels wide and 520 pixels high.
        self.root.geometry("500x520")

        # Prevent the user from manually resizing the application window.
        self.root.resizable(False, False)

        # Initialize an empty list to store pharmacy information.
        # This list will be populated after a KML file is loaded.
        self.pharmacies = []

        # Create and arrange all graphical interface elements.
        self.create_widgets()

    def create_widgets(self):
        """Create the graphical interface."""

        # Create the main title label and display it at the top of the window.
        ttk.Label(
            self.root,
            text="Nearest Pharmacy Finder",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        # Create a button that allows the user to select a KML file.
        # When clicked, it calls the load_file() method.
        ttk.Button(
            self.root,
            text="Select KML File",
            command=self.load_file
        ).pack(pady=5)

        # Create a label to display the name or status of the selected file.
        self.file_label = ttk.Label(
            self.root,
            text="No file selected"
        )

        # Add the file status label to the main window.
        self.file_label.pack(pady=5)

        # Create a label that identifies the latitude input field.
        ttk.Label(
            self.root,
            text="Latitude (WGS84):"
        ).pack(pady=(15, 3))

        # Create an input field where the user enters the latitude.
        self.latitude_entry = ttk.Entry(
            self.root,
            width=25
        )

        # Display the latitude input field in the window.
        self.latitude_entry.pack()

        # Create a label that identifies the longitude input field.
        ttk.Label(
            self.root,
            text="Longitude (WGS84):"
        ).pack(pady=(10, 3))

        # Create an input field where the user enters the longitude.
        self.longitude_entry = ttk.Entry(
            self.root,
            width=25
        )

        # Display the longitude input field in the window.
        self.longitude_entry.pack()

        # Create a button to start the nearest pharmacy search.
        # When clicked, it calls the find_pharmacy() method.
        ttk.Button(
            self.root,
            text="Find Nearest Pharmacy",
            command=self.find_pharmacy
        ).pack(pady=20)

        # Create a label that will display the search result.
        # justify="left" aligns the result text to the left.
        self.result_label = ttk.Label(
            self.root,
            text="",
            justify="left",
            font=("Arial", 10)
        )

        # Add the result label to the main window.
        self.result_label.pack(pady=5)

    def load_file(self):
        """Select and load the KML file."""

        # Open a file selection dialog and allow the user to choose a KML file.
        file_path = filedialog.askopenfilename(
            filetypes=[("KML Files", "*.kml")]
        )

        # Stop the method if the user closes the dialog without selecting a file.
        if not file_path:
            return

        # Try to read the selected file and handle possible errors.
        try:

            # Extract the pharmacy names and coordinates from the selected KML file.
            # Store the resulting list in the application's pharmacies attribute.
            self.pharmacies = read_pharmacies(file_path)

            # Update the file status label to show how many pharmacies were loaded.
            self.file_label.config(
                text=f"Loaded {len(self.pharmacies)} pharmacies"
            )

            # Clear any previously displayed search result.
            self.result_label.config(text="")

        # Catch errors that may occur while reading or processing the KML file.
        except Exception as error:

            # Display an error message containing the corresponding error description.
            messagebox.showerror("File Error", str(error))

    def find_pharmacy(self):
        """Validate user coordinates and find the nearest pharmacy."""

        # Check whether a KML file has been loaded before starting the search.
        if not self.pharmacies:

            # Warn the user that a KML file must be selected first.
            messagebox.showwarning(
                "Warning",
                "Please select a KML file first."
            )

            # Stop the method because there are no pharmacy coordinates to search.
            return

        # Try to read and validate the user's coordinates.
        try:

            # Get the latitude entered by the user and convert it to a float.
            latitude = float(self.latitude_entry.get())

            # Get the longitude entered by the user and convert it to a float.
            longitude = float(self.longitude_entry.get())

            # Check whether the latitude is within its valid geographical range.
            # Valid latitude values range from -90 to +90 degrees.
            if not -90 <= latitude <= 90:
                raise ValueError("Latitude must be between -90 and 90.")

            # Check whether the longitude is within its valid geographical range.
            # Valid longitude values range from -180 to +180 degrees.
            if not -180 <= longitude <= 180:
                raise ValueError("Longitude must be between -180 and 180.")

            # Find the pharmacy with the minimum geographical distance
            # from the user's entered coordinates.
            nearest = find_nearest_pharmacy(
                self.pharmacies,
                latitude,
                longitude
            )

            # Calculate the exact distance to the selected nearest pharmacy.
            # The result is returned in kilometers.
            distance = haversine(
                latitude,
                longitude,
                nearest["latitude"],
                nearest["longitude"]
            )

            # Prepare the result text containing the pharmacy's name,
            # geographical coordinates, and calculated distance.
            # The distance is displayed with three decimal places.
            result = (
                f"Nearest Pharmacy:\n"
                f"{nearest['name']}\n\n"
                f"Latitude: {nearest['latitude']}\n"
                f"Longitude: {nearest['longitude']}\n\n"
                f"Distance: {distance:.3f} km"
            )

            # Update the result label and display the search result in the window.
            self.result_label.config(text=result)

        # Catch invalid numeric inputs and coordinate range errors.
        except ValueError as error:

            # Display an error message to inform the user about the invalid input.
            messagebox.showerror("Input Error", str(error))


# Check whether this Python file is being executed directly.
# This prevents the application from starting automatically if the file is imported
# as a module into another Python program.
if __name__ == "__main__":

    # Create the main Tkinter application window.
    root = tk.Tk()

    # Create an instance of the PharmacyApp class and pass the main window to it.
    app = PharmacyApp(root)

    # Start the Tkinter event loop.
    # This keeps the window open and waits for user interactions such as button clicks.
    root.mainloop()