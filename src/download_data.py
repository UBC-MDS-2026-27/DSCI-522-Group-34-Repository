"""Function to download the UCI student performance mathematics data."""

from pathlib import Path


def download_data(url, output_file):
    """
    Download the UCI student performance ZIP, extract student-mat.csv from the nested student.zip, and save it to output_file.

    Parameters
    ----------
    url : str
        URL of the UCI student performance ZIP file.
    output_file : str or Path
        Where to save student-mat.csv.

    Returns
    -------
    Path
        The path of the saved CSV file.
    """