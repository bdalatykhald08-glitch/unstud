#test the maxmimum file size 
import pytest
from rest_framework.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from curriculum.validators import MaxFileSizeValidator

def test_validator_allows_file():
   validator =  MaxFileSizeValidator(1)

   small_file = SimpleUploadedFile("small.pdf", b"x" * 1024)
   validator(small_file)

   large_file = SimpleUploadedFile("large.pdf", b"x" * (1024 * 1024 + 1))
   with pytest.raises(ValidationError):
      validator(large_file)

