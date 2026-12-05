"""Download the UCI student performance mathematics data."""

from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen
from zipfile import BadZipFile, ZipFile

import click


@click.command()
@click.option(
    "--url",
    required=True,
    help="URL of the outer UCI student performance ZIP archive.",
)
@click.option(
    "--output-file",
    type=click.Path(dir_okay=False, path_type=Path),
    required=True,
    help="Path for the extracted student-mat.csv file.",
)
def main(url: str, output_file: Path) -> None:
    """Download the archive and extract its nested mathematics CSV."""
    try:
        with urlopen(url, timeout=60) as response:
            archive_bytes = response.read()

        with ZipFile(BytesIO(archive_bytes)) as outer_archive:
            nested_zip_name = next(
                (
                    name
                    for name in outer_archive.namelist()
                    if Path(name).name.lower() == "student.zip"
                ),
                None,
            )
            if nested_zip_name is None:
                raise click.ClickException(
                    "The downloaded archive does not contain student.zip."
                )

            nested_zip_bytes = outer_archive.read(nested_zip_name)

        with ZipFile(BytesIO(nested_zip_bytes)) as student_archive:
            math_csv_name = next(
                (
                    name
                    for name in student_archive.namelist()
                    if Path(name).name.lower() == "student-mat.csv"
                ),
                None,
            )
            if math_csv_name is None:
                raise click.ClickException(
                    "student.zip does not contain student-mat.csv."
                )

            csv_bytes = student_archive.read(math_csv_name)

    except (HTTPError, URLError, TimeoutError, OSError) as error:
        raise click.ClickException(f"Could not download the data: {error}") from error
    except BadZipFile as error:
        raise click.ClickException(
            f"The downloaded data is not a valid ZIP archive: {error}"
        ) from error

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_bytes(csv_bytes)
    click.echo(f"Saved mathematics data to {output_file}")


if __name__ == "__main__":
    main()