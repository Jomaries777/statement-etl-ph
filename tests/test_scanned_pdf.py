"""The PDF parsers distinguish scanned statements from other layout failures."""

import pytest
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

from statement_etl_ph.banks.gcash import parse_statement as parse_gcash
from statement_etl_ph.banks.gotyme import parse_statement as parse_gotyme
from statement_etl_ph.models import StatementParseError


@pytest.mark.parametrize("parse", [parse_gcash, parse_gotyme])
def test_image_only_statement_suggests_downloading_the_original(tmp_path, parse):
    statement = tmp_path / "synthetic-scan.pdf"
    canvas = Canvas(str(statement))
    image = Image.new("RGB", (20, 20), "white")
    canvas.drawImage(ImageReader(image), 50, 50, width=200, height=200)
    canvas.showPage()
    canvas.save()

    with pytest.raises(StatementParseError, match="it looks scanned.*Download the original"):
        parse(statement, password="")
