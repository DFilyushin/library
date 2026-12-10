import base64
import unittest
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import MagicMock

from PIL import Image

from dao.book_ext_impl import MongoExtBookDAO
from tools.library_extractor import ZipArchiveProcessor


class FB2ImportTest(unittest.TestCase):
    def test_import_updates_publication_fields_and_resizes_cover(self):
        database = MagicMock()
        collection = database['books']
        collection.update_one.return_value.matched_count = 1
        book_dao = MongoExtBookDAO(database)

        with BytesIO() as raw_cover, Image.new('RGB', (80, 40)) as cover:
            cover.save(raw_cover, 'JPEG')
            encoded_cover = base64.b64encode(raw_cover.getvalue()).decode('ascii')
        fb2 = (
            '<FictionBook><description><title-info>'
            '<annotation><p>Annotation</p></annotation>'
            '<coverpage><image href="#cover.jpg"/></coverpage>'
            '</title-info><publish-info><book-name>Edition</book-name>'
            '<year>2025</year></publish-info></description>'
            f'<binary id="cover.jpg" content-type="image/jpeg">{encoded_cover}</binary>'
            '</FictionBook>'
        ).encode()

        with TemporaryDirectory() as output:
            settings = SimpleNamespace(LIB_ARCHIVE=output, IMAGE_DIR=output, THUMBNAIL_SIZE=(32, 32))
            wiring = SimpleNamespace(settings=settings, book_ext_dao=book_dao)
            ZipArchiveProcessor(wiring).process_archive_item(('123.fb2', fb2))
            with Image.open(Path(output) / '123.jpg') as thumbnail:
                self.assertEqual((thumbnail.format, thumbnail.size), ('JPEG', (32, 16)))

        collection.update_one.assert_called_once_with(
            {'filename': '123'},
            {'$set': {
                'isbn': '',
                'publisher': '',
                'year': '2025',
                'city': '',
                'pub_name': 'Edition',
                'annotation': '<p>Annotation</p>',
            }},
        )
