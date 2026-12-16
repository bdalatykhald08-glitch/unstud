from django.utils.deconstruct import deconstructible
from rest_framework.exceptions import ValidationError

@deconstructible
class MaxFileSizeValidator:

    def __init__(self, max_mb: int):
        self.max_mb = max_mb
        self.max_bytes = max_mb * 1024 * 1024

    def __call__(self, file_obj):
        if not file_obj:
           return
        size = getattr(file_obj, "size", None)
        if size is not None and size > self.max_bytes:
            raise ValidationError( 
               f"file size not equal size allow ({self.max_mb} MB)."
               )

    def __eq__(self, other):
        return (isinstance(other, MaxFileSizeValidator) and self.max_mb == other.max_mb)

 




 