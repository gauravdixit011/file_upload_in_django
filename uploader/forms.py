from django import forms
from .models import UploadedFile


class FileUploadForm(forms.ModelForm):

    class Meta:
        model = UploadedFile

        fields = ['file']

        widgets = {
            'file': forms.ClearableFileInput(
                attrs={
                    'accept': '.pdf,.jpg,.jpeg,.png,.docx'
                }
            )
        }

    def clean_file(self):

        file = self.cleaned_data['file']

        # Maximum size = 2 MB
        max_size = 2 * 1024 * 1024

        if file.size > max_size:
            raise forms.ValidationError(
                "File size must be less than 2 MB."
            )

        # Allowed extensions
        allowed_extensions = [
            '.pdf',
            '.jpg',
            '.jpeg',
            '.png',
            '.docx'
        ]

        file_name = file.name.lower()

        if not any(
            file_name.endswith(ext)
            for ext in allowed_extensions
        ):
            raise forms.ValidationError(
                "Only PDF, JPG, JPEG, PNG and DOCX files are allowed."
            )

        return file